from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEXT_SUFFIXES = {
    ".py",
    ".md",
    ".json",
    ".jsonl",
    ".yml",
    ".yaml",
    ".toml",
    ".cff",
    ".html",
    ".txt",
}
FORBIDDEN_PATHS = (
    "C:" + chr(92) + "Users",
    "C:" + "/Users",
    "/" + "home/",
    "file:" + "///",
)


def _load(path: str):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))


def test_summary_and_status_are_flagged_not_for_inference() -> None:
    summary = _load("docs/results/ozet_v0.1.0.json")
    status = _load("docs/results/model_durumu_v0.1.0.json")
    manifest = _load("data/sentetik_cagri_ciftleri_v1_manifest.json")
    rubric = _load("rubrics/eas_t_transcript_v1.json")

    assert summary["valid_for_inference"] is False
    assert summary["status"] == "sentetik_karsilastirma"
    assert summary["n_models"] == 2
    assert summary["n_pairs"] == 60
    assert summary["n_rows"] == 240
    assert set(summary["executed_models"]) == {"jev_1_13_free", "subq_savant_1_4_free"}
    assert len(summary["requested_models"]) == 4
    assert len(summary["unavailable_requested_models"]) == 4
    for model in summary["by_model"].values():
        assert model["n_calls"] == 120
        assert model["n_pairs"] == 60
        assert model["detection_rate"] is not None

    assert status["valid_for_inference"] is False
    assert all(entry["valid_for_inference"] is False for entry in status["models"].values())
    assert status["models"]["subq_savant_1_4_free"]["status"] == "completed"
    assert status["models"]["subq_savant_1_4_free"]["completed_tasks"] == 120

    assert manifest["valid_for_inference"] is False
    assert manifest["human_validation"] is False
    assert manifest["synthetic"] is True
    assert manifest["n_pairs"] == 60 and manifest["n_calls"] == 120
    assert rubric["valid_for_inference"] is False


def test_result_rows_cover_both_models_and_carry_flag() -> None:
    rows = [
        json.loads(line)
        for line in (ROOT / "docs/results/satir_duzeyi_v0.1.0.jsonl")
        .read_text(encoding="utf-8")
        .splitlines()
        if line.strip()
    ]
    assert len(rows) == 240
    assert all(row["valid_for_inference"] is False for row in rows)
    assert {row["model_key"] for row in rows} == {"jev_1_13_free", "subq_savant_1_4_free"}
    assert len({(row["model_key"], row["task_id"]) for row in rows}) == 240
    raw_dir = ROOT / "docs/results/raw"
    for model_key in ("jev_1_13_free", "subq_savant_1_4_free"):
        assert (raw_dir / f"{model_key}.jsonl").stat().st_size > 0

    pairwise = [
        json.loads(line)
        for line in (ROOT / "docs/results/cift_analizi_v0.1.0.jsonl")
        .read_text(encoding="utf-8")
        .splitlines()
        if line.strip()
    ]
    assert len(pairwise) == 120
    assert all(item["valid_for_inference"] is False for item in pairwise)
    assert {item["model_key"] for item in pairwise} == {
        "jev_1_13_free",
        "subq_savant_1_4_free",
    }


def test_docs_state_self_report_and_synthetic_caveats() -> None:
    for path in ("README.md", "docs/makale.md", "docs/veri_karti.md"):
        text = (ROOT / path).read_text(encoding="utf-8")
        assert "valid_for_inference: false" in text
        assert "öz-bildirim" in text
    paper = (ROOT / "docs/makale.md").read_text(encoding="utf-8")
    assert "insan hakem" in paper
    assert "sentetik" in paper
    assert "HTTP 429" in paper
    assert "Bulgular özeti sonuçlarla" not in paper
    assert "BULGULAR_BASLANGIC" not in paper


def test_no_absolute_local_paths_in_text_files() -> None:
    offenders: list[str] = []
    for path in ROOT.rglob("*"):
        if not path.is_file() or path.suffix not in TEXT_SUFFIXES:
            continue
        if any(
            part in {".git", "__pycache__", ".ruff_cache", ".pytest_cache", ".venv"}
            for part in path.parts
        ):
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        for marker in FORBIDDEN_PATHS:
            if marker in text:
                offenders.append(f"{path.relative_to(ROOT)}: {marker}")
    assert offenders == []
