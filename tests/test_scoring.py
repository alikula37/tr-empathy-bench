from __future__ import annotations

from empathy_bench.eas import ITEM_IDS
from empathy_bench.scoring import (
    decide_detection,
    extract_json_object,
    pairwise_detection,
    parse_chat_response,
    parse_decision_response,
    summarize_all,
    wilson_ci,
)


def test_extract_json_from_code_fence() -> None:
    parsed = extract_json_object('```json\n{"items": {"item_01": 4}}\n```')
    assert parsed["items"]["item_01"] == 4


def test_parse_chat_response() -> None:
    import json

    payload = {
        "items": {item_id: 4 for item_id in ITEM_IDS},
        "evidence": {item_id: "kısa alıntı" for item_id in ITEM_IDS},
    }
    response = json.dumps(payload, ensure_ascii=False)
    parsed = parse_chat_response(response)
    assert parsed["item_scores"]["item_01"] == 4.0
    assert parsed["evidence"]["item_13"] == "kısa alıntı"


def test_parse_decision_response_weighted_labels() -> None:
    answers = []
    for item_id in ITEM_IDS:
        answers.append(
            {
                "type": "score",
                "name": item_id,
                "confidence": 0.8,
                "probabilities": [
                    {"value": 0, "label": "1", "probability": 0.0},
                    {"value": 1, "label": "2", "probability": 0.1},
                    {"value": 2, "label": "3", "probability": 0.2},
                    {"value": 3, "label": "4", "probability": 0.6},
                    {"value": 4, "label": "5", "probability": 0.1},
                ],
            }
        )
    parsed = parse_decision_response({"data": {"answers": answers}})
    assert parsed["item_scores"]["item_01"] == 3.7
    assert parsed["mean_confidence"] == 0.8


def _row(pair_id: str, condition: str, total: float, defect: str = "missing_empathy") -> dict:
    items = {item_id: 3.0 for item_id in ITEM_IDS}
    return {
        "task_id": f"{pair_id}_{condition}",
        "pair_id": pair_id,
        "condition": condition,
        "scenario": "billing_dispute",
        "defect": defect,
        "model_key": "m1",
        "model": "opencode:test/m1",
        "item_scores": items,
        "subscales": {"SI": total / 3, "CB": total / 3, "EI": total / 3},
        "total": total,
        "normalized_100": (total - 13) / 52 * 100,
    }


def test_pairwise_detection_and_summary() -> None:
    rows = [_row("pair_0000", "clean", 50.0), _row("pair_0000", "defect", 42.0)]
    pairwise = pairwise_detection(rows)
    assert len(pairwise) == 1
    assert pairwise[0]["detected"] is True
    assert pairwise[0]["delta_total"] == 8.0
    summary = summarize_all(rows)
    model = summary["by_model"]["m1"]
    assert model["n_pairs"] == 1
    assert model["detection_rate"] == 1.0
    assert model["mean_delta_total"] == 8.0
    assert model["by_defect"]["missing_empathy"]["detected"] == 1


def test_detection_thresholds_and_wilson() -> None:
    assert decide_detection(40, 40)["detected"] is False
    assert decide_detection(40.5, 40)["detected_0_5"] is True
    assert decide_detection(41, 40)["detected_1_0"] is True
    ci = wilson_ci(12, 12)
    assert ci is not None
    assert ci[0] < 1.0 <= ci[1]
