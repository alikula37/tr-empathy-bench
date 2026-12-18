"""EAS-T puan çözümleme, ikili algılama ve özet istatistikleri."""

from __future__ import annotations

import json
import math
import random
import re
import statistics
from collections import defaultdict
from typing import Any

from empathy_bench.eas import (
    ITEM_IDS,
    SUBSCALE_NAMES_TR,
    score_items_from_weighted_labels,
    validate_item_scores,
)


def extract_json_object(text: str) -> dict[str, Any]:
    cleaned = text.strip()
    cleaned = re.sub(r"^```(?:json)?\s*", "", cleaned, flags=re.IGNORECASE)
    cleaned = re.sub(r"\s*```$", "", cleaned)
    start = cleaned.find("{")
    end = cleaned.rfind("}")
    if start < 0 or end <= start:
        raise ValueError("Yanıtta JSON nesnesi bulunamadı")
    candidate = cleaned[start : end + 1]
    try:
        loaded = json.loads(candidate)
    except json.JSONDecodeError as exc:
        raise ValueError(f"JSON çözümlenemedi: {exc}") from exc
    if not isinstance(loaded, dict):
        raise ValueError("JSON kökü nesne olmalı")
    return loaded


def parse_chat_response(text: str) -> dict[str, Any]:
    payload = extract_json_object(text)
    raw_items = payload.get("items")
    if not isinstance(raw_items, dict):
        raise ValueError("JSON içinde 'items' nesnesi yok")
    scores: dict[str, float] = {}
    for item_id in ITEM_IDS:
        if item_id not in raw_items:
            raise ValueError(f"Eksik madde: {item_id}")
        value = raw_items[item_id]
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"{item_id} sayısal olmalı: {value!r}")
        if not float(value).is_integer():
            raise ValueError(f"{item_id} tam sayı olmalı: {value!r}")
        scores[item_id] = float(int(value))
    validate_item_scores(scores)
    evidence_raw = payload.get("evidence", {})
    evidence: dict[str, str] = {}
    if isinstance(evidence_raw, dict):
        for item_id in ITEM_IDS:
            value = evidence_raw.get(item_id)
            if isinstance(value, str):
                evidence[item_id] = value.strip()[:300]
    return {"item_scores": scores, "evidence": evidence}


def parse_chat_batch_response(text: str, task_ids: list[str]) -> dict[str, dict[str, float]]:
    payload = extract_json_object(text)
    raw_results = payload.get("results")
    if not isinstance(raw_results, dict):
        raise ValueError("JSON içinde 'results' nesnesi yok")
    parsed: dict[str, dict[str, float]] = {}
    for task_id in task_ids:
        raw_items = raw_results.get(task_id)
        if not isinstance(raw_items, dict):
            raise ValueError(f"Toplu yanıtta eksik görüşme: {task_id}")
        scores: dict[str, float] = {}
        for item_id in ITEM_IDS:
            if item_id not in raw_items:
                raise ValueError(f"{task_id} için eksik madde: {item_id}")
            value = raw_items[item_id]
            if isinstance(value, bool) or not isinstance(value, (int, float)):
                raise ValueError(f"{task_id}/{item_id} sayısal olmalı: {value!r}")
            if not float(value).is_integer():
                raise ValueError(f"{task_id}/{item_id} tam sayı olmalı: {value!r}")
            scores[item_id] = float(int(value))
        validate_item_scores(scores)
        parsed[task_id] = scores
    return parsed


def parse_decision_response(raw: Any) -> dict[str, Any]:
    data = raw.get("data", raw) if isinstance(raw, dict) else {}
    answers = data.get("answers", []) if isinstance(data, dict) else []
    if not isinstance(answers, list):
        raise ValueError("Karar yanıtında 'answers' listesi yok")
    probabilities: dict[str, dict[int, float]] = {}
    confidences: dict[str, float] = {}
    fallback_scores: dict[str, float] = {}
    for answer in answers:
        if not isinstance(answer, dict) or answer.get("type") != "score":
            continue
        name = str(answer.get("name", ""))
        if name not in ITEM_IDS:
            continue
        distribution: dict[int, float] = {}
        for entry in answer.get("probabilities", []) or []:
            if not isinstance(entry, dict) or "probability" not in entry:
                continue
            try:
                label = int(str(entry.get("label", "")).strip())
            except ValueError:
                try:
                    label = int(float(entry.get("value"))) + 1
                except (TypeError, ValueError) as exc:
                    raise ValueError(f"{name} için geçersiz olasılık etiketi") from exc
            if label not in {1, 2, 3, 4, 5}:
                raise ValueError(f"{name} olasılık etiketi 1-5 olmalı, alınan: {label}")
            distribution[label] = distribution.get(label, 0.0) + float(entry["probability"])
        if distribution:
            total = sum(distribution.values())
            if abs(total - 1.0) > 5e-3:
                raise ValueError(f"{name} olasılık toplamı {total:.4f}, 1 olmalı")
            probabilities[name] = distribution
        elif "score" in answer:
            fallback_scores[name] = float(answer["score"]) + 1.0
        if "confidence" in answer:
            confidences[name] = float(answer["confidence"])
    if probabilities:
        item_scores = score_items_from_weighted_labels(probabilities)
        for name, value in fallback_scores.items():
            if name not in item_scores:
                item_scores[name] = value
    else:
        item_scores = dict(fallback_scores)
    validate_item_scores(item_scores)
    mean_confidence = round(statistics.mean(confidences.values()), 4) if confidences else None
    return {
        "item_scores": item_scores,
        "confidences": confidences,
        "mean_confidence": mean_confidence,
        "probabilities": {
            name: {str(label): round(prob, 6) for label, prob in dist.items()}
            for name, dist in probabilities.items()
        },
    }


def decide_detection(clean_total: float, defect_total: float) -> dict[str, Any]:
    delta = round(float(clean_total) - float(defect_total), 4)
    return {
        "delta_total": delta,
        "delta_normalized_100": round(delta * (100.0 / 52.0), 4),
        "detected": delta > 0.0,
        "detected_0_5": delta >= 0.5,
        "detected_1_0": delta >= 1.0,
    }


def pairwise_detection(rows: list[dict]) -> list[dict]:
    grouped: dict[tuple[str, str], dict[str, dict]] = defaultdict(dict)
    for row in rows:
        grouped[(row["pair_id"], row["model_key"])][row["condition"]] = row
    results: list[dict] = []
    for (pair_id, model_key), conditions in sorted(grouped.items()):
        if "clean" not in conditions or "defect" not in conditions:
            continue
        clean = conditions["clean"]
        defect = conditions["defect"]
        decision = decide_detection(float(clean["total"]), float(defect["total"]))
        results.append(
            {
                "pair_id": pair_id,
                "model_key": model_key,
                "model": clean.get("model", model_key),
                "scenario": clean.get("scenario", ""),
                "defect": clean.get("defect", ""),
                "clean_total": round(float(clean["total"]), 4),
                "defect_total": round(float(defect["total"]), 4),
                "clean_normalized_100": round(float(clean["normalized_100"]), 4),
                "defect_normalized_100": round(float(defect["normalized_100"]), 4),
                **decision,
                "valid_for_inference": False,
            }
        )
    return results


def wilson_ci(successes: int, total: int, z: float = 1.96) -> list[float] | None:
    if total <= 0:
        return None
    phat = successes / total
    denominator = 1 + z**2 / total
    centre = (phat + z**2 / (2 * total)) / denominator
    margin = z * math.sqrt((phat * (1 - phat) + z**2 / (4 * total)) / total) / denominator
    return [round(max(0.0, centre - margin), 4), round(min(1.0, centre + margin), 4)]


def bootstrap_mean_ci(
    values: list[float],
    *,
    n_boot: int = 2000,
    seed: int = 2026,
    alpha: float = 0.05,
) -> list[float] | None:
    if not values:
        return None
    rng = random.Random(seed)
    n = len(values)
    means = []
    for _ in range(n_boot):
        sample = [values[rng.randrange(n)] for _ in range(n)]
        means.append(sum(sample) / n)
    means.sort()
    lower_index = int((alpha / 2) * (n_boot - 1))
    upper_index = int((1 - alpha / 2) * (n_boot - 1))
    return [round(means[lower_index], 4), round(means[upper_index], 4)]


def _mean(values: list[float]) -> float | None:
    return round(statistics.mean(values), 4) if values else None


def summarize_model(rows: list[dict]) -> dict[str, Any]:
    model_rows = [row for row in rows]
    pair_rows = pairwise_detection(model_rows)
    clean_rows = [row for row in model_rows if row["condition"] == "clean"]
    defect_rows = [row for row in model_rows if row["condition"] == "defect"]
    n_pairs = len(pair_rows)

    detections = [item for item in pair_rows if item["detected"]]
    detections_0_5 = [item for item in pair_rows if item["detected_0_5"]]
    detections_1_0 = [item for item in pair_rows if item["detected_1_0"]]
    delta_values = [item["delta_total"] for item in pair_rows]
    delta_norm_values = [item["delta_normalized_100"] for item in pair_rows]

    by_defect: dict[str, dict[str, Any]] = {}
    defects = sorted({item["defect"] for item in pair_rows})
    for defect in defects:
        subset = [item for item in pair_rows if item["defect"] == defect]
        detected = sum(1 for item in subset if item["detected"])
        by_defect[defect] = {
            "n_pairs": len(subset),
            "detected": detected,
            "detection_rate": round(detected / len(subset), 4) if subset else None,
            "wilson_95": wilson_ci(detected, len(subset)),
            "mean_clean_total": _mean([item["clean_total"] for item in subset]),
            "mean_defect_total": _mean([item["defect_total"] for item in subset]),
            "mean_delta_total": _mean([item["delta_total"] for item in subset]),
            "mean_delta_normalized_100": _mean([item["delta_normalized_100"] for item in subset]),
            "detected_0_5": sum(1 for item in subset if item["detected_0_5"]),
            "detected_1_0": sum(1 for item in subset if item["detected_1_0"]),
        }

    subscale_summary: dict[str, dict[str, Any]] = {}
    for subscale, name_tr in SUBSCALE_NAMES_TR.items():
        clean_values = [float(row["subscales"][subscale]) for row in clean_rows]
        defect_values = [float(row["subscales"][subscale]) for row in defect_rows]
        deltas = []
        for pair_id in (item["pair_id"] for item in pair_rows):
            clean_match = next((row for row in clean_rows if row["pair_id"] == pair_id), None)
            defect_match = next((row for row in defect_rows if row["pair_id"] == pair_id), None)
            if clean_match and defect_match:
                deltas.append(
                    float(clean_match["subscales"][subscale])
                    - float(defect_match["subscales"][subscale])
                )
        subscale_summary[subscale] = {
            "name_tr": name_tr,
            "mean_clean": _mean(clean_values),
            "mean_defect": _mean(defect_values),
            "mean_delta": _mean(deltas),
        }

    item_summary: dict[str, dict[str, Any]] = {}
    for item_id in ITEM_IDS:
        clean_values = [float(row["item_scores"][item_id]) for row in clean_rows]
        defect_values = [float(row["item_scores"][item_id]) for row in defect_rows]
        deltas = []
        for item in pair_rows:
            clean_match = next(
                (row for row in clean_rows if row["pair_id"] == item["pair_id"]), None
            )
            defect_match = next(
                (row for row in defect_rows if row["pair_id"] == item["pair_id"]), None
            )
            if clean_match and defect_match:
                deltas.append(
                    float(clean_match["item_scores"][item_id])
                    - float(defect_match["item_scores"][item_id])
                )
        item_summary[item_id] = {
            "mean_clean": _mean(clean_values),
            "mean_defect": _mean(defect_values),
            "mean_delta": _mean(deltas),
        }

    mean_confidences = [
        float(row["mean_confidence"])
        for row in model_rows
        if row.get("mean_confidence") is not None
    ]
    mean_latencies = [
        float(row["latency_s"]) for row in model_rows if row.get("latency_s") is not None
    ]
    return {
        "n_calls": len(model_rows),
        "n_pairs": n_pairs,
        "detected": len(detections),
        "detection_rate": round(len(detections) / n_pairs, 4) if n_pairs else None,
        "wilson_95": wilson_ci(len(detections), n_pairs),
        "detected_0_5": len(detections_0_5),
        "detection_rate_0_5": round(len(detections_0_5) / n_pairs, 4) if n_pairs else None,
        "detected_1_0": len(detections_1_0),
        "detection_rate_1_0": round(len(detections_1_0) / n_pairs, 4) if n_pairs else None,
        "mean_clean_total": _mean([float(row["total"]) for row in clean_rows]),
        "mean_defect_total": _mean([float(row["total"]) for row in defect_rows]),
        "mean_clean_normalized_100": _mean([float(row["normalized_100"]) for row in clean_rows]),
        "mean_defect_normalized_100": _mean([float(row["normalized_100"]) for row in defect_rows]),
        "mean_delta_total": _mean(delta_values),
        "mean_delta_normalized_100": _mean(delta_norm_values),
        "delta_total_bootstrap_95": bootstrap_mean_ci(delta_values),
        "delta_normalized_bootstrap_95": bootstrap_mean_ci(delta_norm_values),
        "by_defect": by_defect,
        "by_subscale": subscale_summary,
        "by_item": item_summary,
        "mean_confidence": _mean(mean_confidences),
        "mean_latency_s": _mean(mean_latencies),
    }


def summarize_all(rows: list[dict], model_meta: dict[str, dict] | None = None) -> dict[str, Any]:
    grouped: dict[str, list[dict]] = defaultdict(list)
    for row in rows:
        grouped[row["model_key"]].append(row)
    by_model: dict[str, Any] = {}
    for model_key, model_rows in sorted(grouped.items()):
        summary = summarize_model(model_rows)
        meta = (model_meta or {}).get(model_key, {})
        summary["model"] = next((row.get("model", model_key) for row in model_rows), model_key)
        summary["label"] = meta.get("label", model_key)
        summary["provider_id"] = meta.get("provider_id", "")
        summary["model_id"] = meta.get("model_id", "")
        summary["api"] = meta.get("api", "")
        summary["role"] = meta.get("role", "")
        by_model[model_key] = summary

    disagreements = []
    task_scores: dict[tuple[str, str], dict[str, float]] = defaultdict(dict)
    for row in rows:
        task_scores[(row["pair_id"], row["condition"])][row["model_key"]] = float(row["total"])
    for scores in task_scores.values():
        values = list(scores.values())
        if len(values) >= 2:
            disagreements.append(max(values) - min(values))
    return {
        "n_rows": len(rows),
        "n_pairs": len({row["pair_id"] for row in rows}),
        "n_models": len(by_model),
        "by_model": by_model,
        "model_disagreement": {
            "mean_abs_total_difference": _mean(disagreements),
            "max_abs_total_difference": round(max(disagreements), 4) if disagreements else None,
        },
    }
