from __future__ import annotations

import json
from pathlib import Path

import pytest

from empathy_bench.eas import (
    ITEM_IDS,
    compute_scores,
    load_rubric,
    score_items_from_weighted_labels,
)

ROOT = Path(__file__).resolve().parents[1]


def test_eas_2022_items_and_subscales() -> None:
    raw = json.loads((ROOT / "rubrics" / "eas_2022.json").read_text(encoding="utf-8"))
    assert raw["source"]["doi"] == "10.14744/nci.2022.55649"
    assert len(raw["items"]) == 13
    assert raw["subscales"]["SI"]["items"] == [1, 4, 10, 12]
    assert raw["subscales"]["CB"]["items"] == [2, 5, 6, 8, 11]
    assert raw["subscales"]["EI"]["items"] == [3, 7, 9, 13]
    assert raw["scale"]["reverse_items"] == []
    assert raw["scale"]["total_min"] == 13
    assert raw["scale"]["total_max"] == 65


def test_eas_t_rubric_loads_with_13_items() -> None:
    rubric = load_rubric(ROOT / "rubrics" / "eas_t_transcript_v1.json")
    assert len(rubric.items) == 13
    assert rubric.item_ids == ITEM_IDS
    assert rubric.valid_for_inference is False
    assert {item.subscale for item in rubric.items} == {"SI", "CB", "EI"}
    for item in rubric.items:
        assert sorted(item.anchors) == [1, 2, 3, 4, 5]


def test_sum_formula_min_and_max() -> None:
    low = compute_scores({item_id: 1 for item_id in ITEM_IDS})
    high = compute_scores({item_id: 5 for item_id in ITEM_IDS})
    assert low["total"] == 13
    assert low["normalized_100"] == 0
    assert low["subscales"] == {"SI": 4, "CB": 5, "EI": 4}
    assert high["total"] == 65
    assert high["normalized_100"] == 100
    assert high["subscales"] == {"SI": 20, "CB": 25, "EI": 20}


def test_no_reverse_scoring_and_invalid_values() -> None:
    scores = {item_id: 3 for item_id in ITEM_IDS}
    scores["item_01"] = 5
    result = compute_scores(scores)
    assert result["subscales"]["SI"] == 14
    with pytest.raises(ValueError):
        compute_scores({item_id: 3 for item_id in ITEM_IDS[:-1]})
    with pytest.raises(ValueError):
        compute_scores({**{item_id: 3 for item_id in ITEM_IDS}, "item_01": 6})


def test_eas_t_v2_adds_turn_taking_and_asr_rules() -> None:
    raw_v1 = json.loads((ROOT / "rubrics" / "eas_t_transcript_v1.json").read_text(encoding="utf-8"))
    raw_v2 = json.loads((ROOT / "rubrics" / "eas_t_transcript_v2.json").read_text(encoding="utf-8"))
    assert raw_v1["version"] == "eas_t_transcript_v1"
    assert "supersedes" not in raw_v1
    assert raw_v2["version"] == "eas_t_transcript_v2"
    assert raw_v2["supersedes"] == "eas_t_transcript_v1"
    assert raw_v2["valid_for_inference"] is False

    rubric = load_rubric(ROOT / "rubrics" / "eas_t_transcript_v2.json")
    assert len(rubric.items) == 13
    assert rubric.item_ids == ITEM_IDS
    assert rubric.valid_for_inference is False
    for item in rubric.items:
        if item.subscale in {"SI", "CB"}:
            for anchor in item.anchors.values():
                lowered = anchor.lower()
                assert any(
                    marker in lowered
                    for marker in ("sözünü kes", "söz kes", "monolog", "konuşma alanı")
                )
    instructions = " ".join(rubric.instructions)
    assert "ASR" in instructions
    assert "imla" in instructions.lower()
    assert "monolog" in instructions.lower()
    assert "konuşma alanı" in instructions.lower()


def test_weighted_labels_are_one_to_five() -> None:
    distributions = {item_id: {1: 0.0, 2: 0.05, 3: 0.23, 4: 0.66, 5: 0.06} for item_id in ITEM_IDS}
    item_scores = score_items_from_weighted_labels(distributions)
    assert item_scores["item_01"] == pytest.approx(3.73)
