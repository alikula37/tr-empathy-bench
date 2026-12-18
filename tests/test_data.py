from __future__ import annotations

from collections import Counter

from empathy_bench.data import (
    DEFECTS,
    SCENARIO_KEYS,
    build_manifest,
    build_pairs,
    pair_rows,
)


def test_balanced_dataset_has_full_factorial() -> None:
    pairs = build_pairs(n_pairs=60, seed=2026)
    assert len(pairs) == 60
    combos = Counter((pair.scenario, pair.defect) for pair in pairs)
    assert len(combos) == len(SCENARIO_KEYS) * len(DEFECTS)
    assert set(combos.values()) == {1}
    assert {pair.pair_id for pair in pairs} == {f"pair_{index:04d}" for index in range(60)}


def test_every_pair_differs_and_marks_synthetic() -> None:
    pairs = build_pairs(n_pairs=60, seed=2026)
    for pair in pairs:
        assert pair.clean_turns != pair.defect_turns
        assert all(turn.role in {"customer", "agent"} for turn in pair.clean_turns)
        assert all(turn.role in {"customer", "agent"} for turn in pair.defect_turns)
    rows = pair_rows(pairs)
    assert len(rows) == 120
    assert all(row["synthetic"] is True for row in rows)
    assert all(row["valid_for_inference"] is False for row in rows)
    manifest = build_manifest(rows, seed=2026)
    assert manifest["n_pairs"] == 60
    assert manifest["n_calls"] == 120
    assert manifest["valid_for_inference"] is False
    assert manifest["human_validation"] is False
    assert manifest["defects"] == {defect: 12 for defect in DEFECTS}


def test_premature_close_is_shorter() -> None:
    pairs = build_pairs(n_pairs=60, seed=2026)
    premature = [pair for pair in pairs if pair.defect == "premature_close"]
    assert premature
    for pair in premature:
        assert len(pair.defect_turns) < len(pair.clean_turns)
        assert pair.defect_turns[-1].text.endswith("İyi günler.")
