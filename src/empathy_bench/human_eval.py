"""İnsan hakem örnekleme, kör form üretimi ve uyum metrikleri.

Bu modül ağ çağrısı yapmaz ve model çalıştırmaz. Yalnızca deterministik
örnekleme, kör form üretimi ve hakem/model uyum istatistiklerini hesaplar.
Tüm çıktılar ``valid_for_inference: false`` taşır.
"""

from __future__ import annotations

import random
import statistics
from collections import Counter, defaultdict
from collections.abc import Iterable, Mapping, Sequence
from typing import Any

from empathy_bench.eas import ITEM_IDS
from empathy_bench.prompt import format_transcript

DEFAULT_SAMPLE_SIZE = 40
DEFAULT_SEED = 2026
ALPHA_THRESHOLD = 0.67
KAPPA_THRESHOLD = 0.60
SPEARMAN_THRESHOLD = 0.70
TOTAL_MIN = 13
TOTAL_MAX = 65


def _as_float(value: Any) -> float | None:
    if value is None or value == "":
        return None
    try:
        return float(value)
    except (TypeError, ValueError):
        return None


def _valid_score(value: float | None) -> bool:
    return value is not None and 1.0 <= value <= 5.0


def stratified_annotation_sample(
    rows: Sequence[Mapping[str, Any]],
    n: int = DEFAULT_SAMPLE_SIZE,
    seed: int = DEFAULT_SEED,
) -> list[dict[str, Any]]:
    """Temiz ve kusurlu çağrılardan tabakalı, deterministik Kör örneklem seçer."""
    if n < 2:
        raise ValueError("Örneklem boyutu en az 2 olmalı")
    clean = [dict(row) for row in rows if row.get("condition") == "clean"]
    defect = [dict(row) for row in rows if row.get("condition") == "defect"]
    n_clean = n // 2
    n_defect = n - n_clean
    if len(clean) < n_clean or len(defect) < n_defect:
        raise ValueError(
            f"Yetersiz satır: clean={len(clean)} (gereken {n_clean}), "
            f"defect={len(defect)} (gereken {n_defect})"
        )

    rng = random.Random(seed)
    clean_groups: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in clean:
        clean_groups[str(row.get("scenario", ""))].append(row)
    defect_groups: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for row in defect:
        defect_groups[str(row.get("defect", ""))].append(row)
    for group in (*clean_groups.values(), *defect_groups.values()):
        rng.shuffle(group)

    selected_clean = _round_robin(clean_groups, n_clean)
    selected_defect = _round_robin(defect_groups, n_defect)
    selected = selected_clean + selected_defect
    rng.shuffle(selected)
    return selected


def _round_robin(
    groups: dict[str, list[dict[str, Any]]],
    limit: int,
) -> list[dict[str, Any]]:
    keys = sorted(groups)
    selected: list[dict[str, Any]] = []
    position = 0
    while len(selected) < limit:
        progressed = False
        for offset in range(len(keys)):
            key = keys[(position + offset) % len(keys)]
            if groups[key]:
                selected.append(groups[key].pop())
                progressed = True
                if len(selected) == limit:
                    break
        if not progressed:
            break
        position = (position + 1) % len(keys)
    return selected


def build_annotation_form(
    rows: Sequence[Mapping[str, Any]],
    n: int = DEFAULT_SAMPLE_SIZE,
    seed: int = DEFAULT_SEED,
) -> tuple[list[dict[str, Any]], dict[str, dict[str, Any]]]:
    """Kör annotation formu satırlarını ve ayrı anahtar eşlemesini üretir."""
    sample = stratified_annotation_sample(rows, n=n, seed=seed)
    form_rows: list[dict[str, Any]] = []
    key: dict[str, dict[str, Any]] = {}
    for index, row in enumerate(sample, start=1):
        annotation_id = f"ann_{index:04d}"
        form_rows.append(
            {
                "annotation_id": annotation_id,
                "transcript": format_transcript(row.get("turns", [])),
                "item_scores": {item_id: None for item_id in ITEM_IDS},
                "annotator_id": "",
                "notes": "",
                "confidence": None,
                "valid_for_inference": False,
            }
        )
        key[annotation_id] = {
            "pair_id": row.get("pair_id", ""),
            "condition": row.get("condition", ""),
            "defect": row.get("defect", ""),
            "defect_label_tr": row.get("defect_label_tr", ""),
            "scenario": row.get("scenario", ""),
            "domain": row.get("domain", ""),
            "seed_id": row.get("seed_id", ""),
        }
    return form_rows, key


def rank_values(values: Sequence[float]) -> list[float]:
    order = sorted(range(len(values)), key=lambda index: values[index])
    ranks = [0.0] * len(values)
    start = 0
    while start < len(order):
        end = start
        while end + 1 < len(order) and values[order[end + 1]] == values[order[start]]:
            end += 1
        average_rank = (start + end) / 2.0 + 1.0
        for position in range(start, end + 1):
            ranks[order[position]] = average_rank
        start = end + 1
    return ranks


def pearson_correlation(x: Sequence[float], y: Sequence[float]) -> float:
    if len(x) != len(y):
        raise ValueError("Diziler aynı uzunlukta olmalı")
    if len(x) < 2:
        raise ValueError("Pearson için en az 2 gözlem gerekli")
    mean_x = sum(x) / len(x)
    mean_y = sum(y) / len(y)
    covariance = sum((a - mean_x) * (b - mean_y) for a, b in zip(x, y, strict=True))
    variance_x = sum((a - mean_x) ** 2 for a in x)
    variance_y = sum((b - mean_y) ** 2 for b in y)
    if variance_x == 0 or variance_y == 0:
        raise ValueError("Değişkenlik yok; korelasyon tanımsız")
    return covariance / (variance_x * variance_y) ** 0.5


def spearman_correlation(x: Sequence[float], y: Sequence[float]) -> float:
    if len(x) != len(y):
        raise ValueError("Diziler aynı uzunlukta olmalı")
    return pearson_correlation(rank_values(x), rank_values(y))


def permutation_p_value(
    x: Sequence[float],
    y: Sequence[float],
    n_permutations: int = 2000,
    seed: int = DEFAULT_SEED,
) -> float:
    observed = abs(spearman_correlation(x, y))
    shuffled = list(y)
    rng = random.Random(seed)
    extreme = 0
    for _ in range(n_permutations):
        rng.shuffle(shuffled)
        try:
            rho = abs(spearman_correlation(x, shuffled))
        except ValueError:
            continue
        if rho >= observed - 1e-12:
            extreme += 1
    return (extreme + 1) / (n_permutations + 1)


def cohen_kappa(a: Sequence[Any], b: Sequence[Any]) -> float:
    if len(a) != len(b):
        raise ValueError("İki hakem dizisi aynı uzunlukta olmalı")
    if not a:
        raise ValueError("Kappa için en az 1 gözlem gerekli")
    count = len(a)
    labels = sorted(set(a) | set(b), key=str)
    observed = sum(1 for x, y in zip(a, b, strict=True) if x == y) / count
    freq_a = Counter(a)
    freq_b = Counter(b)
    expected = sum((freq_a[label] / count) * (freq_b[label] / count) for label in labels)
    if expected >= 1.0:
        return 1.0 if observed >= 1.0 else 0.0
    return (observed - expected) / (1.0 - expected)


def krippendorff_alpha_ordinal(
    units: Sequence[Sequence[float | None] | Mapping[str, Any]],
) -> float:
    """Sıralı Krippendorff alfasını eksik veriye toleranslı hesaplar."""
    parsed: list[list[float]] = []
    total_ratings = 0
    marginal: Counter[float] = Counter()
    for unit in units:
        if isinstance(unit, Mapping):
            raw_values: Iterable[Any] = unit.values()
        else:
            raw_values = unit
        values = [value for value in (_as_float(item) for item in raw_values) if value is not None]
        if len(values) >= 2:
            parsed.append(values)
            total_ratings += len(values)
            marginal.update(values)
    if not parsed:
        raise ValueError("Krippendorff alfası için en az iki puanlı birim gerekli")
    all_values = sorted(marginal)
    if len(all_values) < 2:
        return 1.0

    def delta_squared(first: float, second: float) -> float:
        if first == second:
            return 0.0
        low, high = (first, second) if first < second else (second, first)
        cumulative = sum(marginal[value] for value in all_values if low <= value <= high)
        return (cumulative - (marginal[low] + marginal[high]) / 2.0) ** 2

    observed_sum = 0.0
    for values in parsed:
        count = len(values)
        if count < 2:
            continue
        pair_sum = 0.0
        for i, first in enumerate(values):
            for j, second in enumerate(values):
                if i != j:
                    pair_sum += delta_squared(first, second)
        observed_sum += pair_sum / (count - 1)
    observed_disagreement = observed_sum / total_ratings

    expected_sum = 0.0
    for first in all_values:
        for second in all_values:
            expected_sum += marginal[first] * marginal[second] * delta_squared(first, second)
    expected_disagreement = expected_sum / (total_ratings * (total_ratings - 1))
    if expected_disagreement == 0:
        return 1.0
    return 1.0 - observed_disagreement / expected_disagreement


def total_score_band(total: float) -> int:
    if total <= 30:
        return 0
    if total <= 47:
        return 1
    return 2


def _extract_item_scores(row: Mapping[str, Any]) -> dict[str, float] | None:
    raw_scores = row.get("item_scores")
    if not isinstance(raw_scores, Mapping):
        raw_scores = {item_id: row.get(item_id) for item_id in ITEM_IDS}
    scores: dict[str, float] = {}
    for item_id in ITEM_IDS:
        value = _as_float(raw_scores.get(item_id))
        if not _valid_score(value):
            return None
        scores[item_id] = float(value)
    return scores


def _annotator_pairs(
    ratings: Mapping[str, Mapping[str, dict[str, float]]],
) -> list[tuple[str, str]]:
    annotators = sorted(
        {annotator for by_annotator in ratings.values() for annotator in by_annotator}
    )
    return [
        (annotators[i], annotators[j])
        for i in range(len(annotators))
        for j in range(i + 1, len(annotators))
    ]


def evaluate_agreement(
    annotation_rows: Sequence[Mapping[str, Any]],
    key: Mapping[str, Mapping[str, Any]],
    model_scores: Mapping[tuple[str, str], float] | None = None,
) -> dict[str, Any]:
    """Hakem uyumu ve varsa model-hakem korelasyonunu hesaplar."""
    ratings: dict[str, dict[str, dict[str, float]]] = defaultdict(dict)
    skipped = 0
    for row in annotation_rows:
        annotation_id = str(row.get("annotation_id", ""))
        annotator_id = str(row.get("annotator_id", "") or "").strip()
        scores = _extract_item_scores(row)
        if not annotation_id or not annotator_id or scores is None:
            skipped += 1
            continue
        ratings[annotation_id][annotator_id] = scores

    if not ratings:
        raise ValueError("Geçerli hakem puanı bulunamadı")
    annotators = sorted({name for by_annotator in ratings.values() for name in by_annotator})

    units_by_item: dict[str, list[list[float]]] = {item_id: [] for item_id in ITEM_IDS}
    all_units: list[list[float]] = []
    for by_annotator in ratings.values():
        for item_id in ITEM_IDS:
            values = [scores[item_id] for scores in by_annotator.values()]
            if values:
                units_by_item[item_id].append(values)
                all_units.append(values)

    alpha_by_item: dict[str, float | None] = {}
    for item_id, units in units_by_item.items():
        alpha_by_item[item_id] = krippendorff_alpha_ordinal(units) if units else None
    alpha_overall = krippendorff_alpha_ordinal(all_units)

    pairs = _annotator_pairs(ratings)
    kappa_by_item: dict[str, float | None] = {}
    for item_id in ITEM_IDS:
        pair_values: list[float] = []
        for first, second in pairs:
            first_values: list[float] = []
            second_values: list[float] = []
            for annotation_id in sorted(ratings):
                by_annotator = ratings[annotation_id]
                if first in by_annotator and second in by_annotator:
                    first_values.append(by_annotator[first][item_id])
                    second_values.append(by_annotator[second][item_id])
            if first_values:
                pair_values.append(cohen_kappa(first_values, second_values))
        kappa_by_item[item_id] = statistics.fmean(pair_values) if pair_values else None

    valid_kappas = [value for value in kappa_by_item.values() if value is not None]
    kappa_mean = statistics.fmean(valid_kappas) if valid_kappas else None

    binned_values: list[float] = []
    for first, second in pairs:
        first_bins: list[int] = []
        second_bins: list[int] = []
        for annotation_id in sorted(ratings):
            by_annotator = ratings[annotation_id]
            if first in by_annotator and second in by_annotator:
                first_bins.append(total_score_band(sum(by_annotator[first].values())))
                second_bins.append(total_score_band(sum(by_annotator[second].values())))
        if first_bins:
            binned_values.append(cohen_kappa(first_bins, second_bins))
    kappa_binned = statistics.fmean(binned_values) if binned_values else None

    human_totals: dict[str, float] = {}
    for annotation_id, by_annotator in ratings.items():
        human_totals[annotation_id] = statistics.fmean(
            sum(scores.values()) for scores in by_annotator.values()
        )

    spearman_result: dict[str, Any] | None = None
    if model_scores:
        human_values: list[float] = []
        model_values: list[float] = []
        for annotation_id in sorted(human_totals):
            info = key.get(annotation_id, {})
            model_key = (str(info.get("pair_id", "")), str(info.get("condition", "")))
            if model_key in model_scores:
                human_values.append(human_totals[annotation_id])
                model_values.append(float(model_scores[model_key]))
        if len(human_values) >= 3:
            rho = spearman_correlation(human_values, model_values)
            spearman_result = {
                "rho": round(rho, 6),
                "p_value": round(permutation_p_value(human_values, model_values), 6),
                "n": len(human_values),
                "threshold": SPEARMAN_THRESHOLD,
            }

    alpha_ok = alpha_overall >= ALPHA_THRESHOLD
    kappa_ok = kappa_mean is not None and kappa_mean >= KAPPA_THRESHOLD
    spearman_ok = spearman_result is not None and spearman_result["rho"] >= SPEARMAN_THRESHOLD
    return {
        "valid_for_inference": False,
        "human_validation": "pilot" if len(annotators) >= 2 else "tek_hakem",
        "n_annotations": len(ratings),
        "n_annotators": len(annotators),
        "n_skipped_rows": skipped,
        "krippendorff_alpha_ordinal": {
            "overall": round(alpha_overall, 6),
            "by_item": {
                item_id: (round(value, 6) if value is not None else None)
                for item_id, value in alpha_by_item.items()
            },
            "threshold": ALPHA_THRESHOLD,
        },
        "cohen_kappa": {
            "mean_by_item": round(kappa_mean, 6) if kappa_mean is not None else None,
            "by_item": {
                item_id: (round(value, 6) if value is not None else None)
                for item_id, value in kappa_by_item.items()
            },
            "binned_total_mean": round(kappa_binned, 6) if kappa_binned is not None else None,
            "n_rater_pairs": len(pairs),
            "threshold": KAPPA_THRESHOLD,
        },
        "spearman_model_human": spearman_result,
        "thresholds_met": {
            "alpha": alpha_ok,
            "kappa": kappa_ok,
            "spearman": spearman_ok,
        },
        "warning_tr": (
            "Bu çıktı pilot bir insan hakem analizidir; eşikler aşılsa bile "
            "valid_for_inference bayrağını otomatik olarak kaldırmaz. Manuel "
            "inceleme ve ayrı bir doğrulama protokolü gerekir."
        ),
    }
