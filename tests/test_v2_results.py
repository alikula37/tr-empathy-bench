from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "docs" / "results"
REQUESTED = {
    "gemini_decision_1",
    "jev_1_14",
    "hy4_flash",
    "mimo_v2_6_flash",
}


def _jsonl(path: Path) -> list[dict]:
    return [
        json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()
    ]


def test_v2_result_rows_cover_all_four_models_and_both_conditions() -> None:
    rows = _jsonl(RESULTS / "satir_duzeyi_v0.2.0.jsonl")
    assert len(rows) == 480
    assert {row["model_key"] for row in rows} == REQUESTED
    assert len({(row["model_key"], row["task_id"]) for row in rows}) == 480
    assert all(row["valid_for_inference"] is False for row in rows)
    for model_key in REQUESTED:
        model_rows = [row for row in rows if row["model_key"] == model_key]
        assert len(model_rows) == 120
        assert sum(row["condition"] == "clean" for row in model_rows) == 60
        assert sum(row["condition"] == "defect" for row in model_rows) == 60
    assert all("item_13" in row["item_scores"] for row in rows)


def test_v2_status_marks_all_requested_models_completed() -> None:
    status = json.loads((RESULTS / "model_durumu_v0.2.0.json").read_text(encoding="utf-8"))
    assert status["version"] == "model_durumu_v2"
    assert status["valid_for_inference"] is False
    assert status["requested"] == [
        "gemini_decision_1",
        "jev_1_14",
        "hy4_flash",
        "mimo_v2_6_flash",
    ]
    assert set(status["models"]) == REQUESTED
    for model_key in REQUESTED:
        entry = status["models"][model_key]
        assert entry["status"] == "completed"
        assert entry["completed_tasks"] == 120
        assert entry["total_tasks"] == 120
        assert entry["valid_for_inference"] is False


def test_v2_summary_and_pairwise_are_flagged_and_cover_pairs() -> None:
    summary = json.loads((RESULTS / "ozet_v0.2.0.json").read_text(encoding="utf-8"))
    assert summary["valid_for_inference"] is False
    assert summary["schema"] == "tr_empathy_bench_ozet_v2"
    assert summary["status"] == "yarisentetik_karsilastirma"
    assert summary["n_pairs"] == 60
    assert summary["n_rows"] == 480
    assert summary["n_models"] == 4
    assert set(summary["executed_models"]) == REQUESTED
    assert summary["unavailable_requested_models"] == []
    assert summary["rubric"]["version"] == "eas_t_transcript_v2"
    assert summary["rubric"]["valid_for_inference"] is False
    assert summary["dataset"]["semi_synthetic"] is True
    assert summary["dataset"]["valid_for_inference"] is False

    pairwise = _jsonl(RESULTS / "cift_analizi_v0.2.0.jsonl")
    assert len(pairwise) == 240
    assert {item["model_key"] for item in pairwise} == REQUESTED
    assert all(item["valid_for_inference"] is False for item in pairwise)


def test_v2_raw_responses_exist_and_are_flagged() -> None:
    raw_dir = RESULTS / "raw_v0.2.0"
    expected_lines = {
        "gemini_decision_1": 120,
        "jev_1_14": 120,
        "hy4_flash": 15,
        "mimo_v2_6_flash": 15,
    }
    for model_key, expected in expected_lines.items():
        records = _jsonl(raw_dir / f"{model_key}.jsonl")
        assert len(records) == expected
        assert all(record["valid_for_inference"] is False for record in records)
