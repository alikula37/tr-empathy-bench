from __future__ import annotations

import csv
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path

import pytest

from empathy_bench.eas import ITEM_IDS
from empathy_bench.human_eval import (
    build_annotation_form,
    cohen_kappa,
    evaluate_agreement,
    krippendorff_alpha_ordinal,
    permutation_p_value,
    spearman_correlation,
    stratified_annotation_sample,
)

ROOT = Path(__file__).resolve().parents[1]
DATASET_PATH = ROOT / "data" / "gercekci_cagri_ciftleri_v2.jsonl"


def _dataset_rows() -> list[dict]:
    return [
        json.loads(line)
        for line in DATASET_PATH.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def test_cohen_kappa_known_cases() -> None:
    assert cohen_kappa([1, 1, 2, 2], [1, 1, 2, 2]) == pytest.approx(1.0)
    assert cohen_kappa([1, 1, 0, 0], [1, 0, 1, 0]) == pytest.approx(0.0)
    with pytest.raises(ValueError):
        cohen_kappa([1, 2], [1])


def test_spearman_and_permutation_p_value() -> None:
    x = [1, 2, 3, 4, 5]
    assert spearman_correlation(x, [10, 20, 30, 40, 50]) == pytest.approx(1.0)
    assert spearman_correlation(x, [50, 40, 30, 20, 10]) == pytest.approx(-1.0)
    assert 0.0 < permutation_p_value(x, [10, 20, 30, 40, 50], n_permutations=199) < 0.05
    with pytest.raises(ValueError):
        spearman_correlation(x, [1, 1, 1, 1, 1])


def test_krippendorff_alpha_ordinal() -> None:
    assert krippendorff_alpha_ordinal([[1, 1], [2, 2], [3, 3]]) == pytest.approx(1.0)
    assert krippendorff_alpha_ordinal([[1, None, 1], [2, 2, None], [3, 3, 3]]) == pytest.approx(1.0)
    assert krippendorff_alpha_ordinal([[1, 2], [1, 2]]) == pytest.approx(-0.5)
    imperfect = krippendorff_alpha_ordinal([[1, 2], [2, 3], [3, 3]])
    assert imperfect < 1.0
    with pytest.raises(ValueError):
        krippendorff_alpha_ordinal([])


def test_stratified_sample_balance_and_determinism() -> None:
    rows = _dataset_rows()
    first = stratified_annotation_sample(rows, n=40, seed=2026)
    second = stratified_annotation_sample(rows, n=40, seed=2026)
    assert len(first) == 40
    assert len({(row["pair_id"], row["condition"]) for row in first}) == 40
    assert Counter(row["condition"] for row in first) == {"clean": 20, "defect": 20}
    assert Counter(row["defect"] for row in first if row["condition"] == "defect") == {
        "missing_empathy": 4,
        "dismissive_tone": 4,
        "empty_reassurance": 4,
        "premature_close": 4,
        "overtalk": 4,
    }
    assert [(row["pair_id"], row["condition"]) for row in first] == [
        (row["pair_id"], row["condition"]) for row in second
    ]


def test_annotation_form_is_blind() -> None:
    form, key = build_annotation_form(_dataset_rows(), n=40, seed=2026)
    assert len(form) == 40
    assert len(key) == 40
    forbidden = {"pair_id", "condition", "defect", "defect_label_tr", "scenario", "seed_id"}
    for row in form:
        assert set(row) == {
            "annotation_id",
            "transcript",
            "item_scores",
            "annotator_id",
            "notes",
            "confidence",
            "valid_for_inference",
        }
        assert forbidden.isdisjoint(row)
        assert row["valid_for_inference"] is False
        assert "[00:" in row["transcript"]
        assert set(row["item_scores"]) == set(ITEM_IDS)
        assert row["annotation_id"] in key
    assert set(key) == {row["annotation_id"] for row in form}


def test_annotation_export_script_writes_blind_form_and_key(tmp_path: Path) -> None:
    out_dir = tmp_path / "ann"
    subprocess.run(
        [
            sys.executable,
            str(ROOT / "scripts" / "export_annotation_batch.py"),
            "--out-dir",
            str(out_dir),
        ],
        check=True,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )
    form_rows = [
        json.loads(line)
        for line in (out_dir / "annotasyon_formu.jsonl").read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    key_payload = json.loads((out_dir / "kor_anahtar.json").read_text(encoding="utf-8"))
    guidance = (out_dir / "hakem_yondergesi.md").read_text(encoding="utf-8")
    with (out_dir / "annotasyon_formu.csv").open(encoding="utf-8", newline="") as handle:
        csv_rows = list(csv.DictReader(handle))
    assert len(form_rows) == 40
    assert len(csv_rows) == 40
    assert key_payload["valid_for_inference"] is False
    assert key_payload["blind_form"] is True
    assert "valid_for_inference: false" in guidance
    assert all(row["valid_for_inference"] is False for row in form_rows)
    serialized_form = (out_dir / "annotasyon_formu.jsonl").read_text(encoding="utf-8")
    for forbidden in ('"condition"', '"defect"', '"pair_id"', '"scenario"'):
        assert forbidden not in serialized_form
    assert Counter(info["condition"] for info in key_payload["key"].values()) == {
        "clean": 20,
        "defect": 20,
    }


def test_evaluate_agreement_perfect_ratings() -> None:
    annotations: list[dict] = []
    key: dict[str, dict] = {}
    model_scores: dict[tuple[str, str], float] = {}
    for index, score in enumerate([1, 2, 3, 4], start=1):
        annotation_id = f"ann_{index:04d}"
        condition = "clean" if index % 2 else "defect"
        key[annotation_id] = {"pair_id": f"v2_pair_{index:04d}", "condition": condition}
        model_scores[(f"v2_pair_{index:04d}", condition)] = float(score * 13)
        for annotator in ("h1", "h2"):
            annotations.append(
                {
                    "annotation_id": annotation_id,
                    "annotator_id": annotator,
                    "item_scores": {item_id: float(score) for item_id in ITEM_IDS},
                }
            )
    result = evaluate_agreement(annotations, key, model_scores=model_scores)
    assert result["valid_for_inference"] is False
    assert result["human_validation"] == "pilot"
    assert result["krippendorff_alpha_ordinal"]["overall"] == pytest.approx(1.0)
    assert result["cohen_kappa"]["mean_by_item"] == pytest.approx(1.0)
    assert result["spearman_model_human"]["rho"] == pytest.approx(1.0)
    assert all(result["thresholds_met"].values())
    assert "valid_for_inference" in result["warning_tr"] or "bayrağını" in result["warning_tr"]


def test_evaluate_agreement_requires_valid_rows() -> None:
    with pytest.raises(ValueError):
        evaluate_agreement(
            [{"annotation_id": "ann_0001", "annotator_id": "h1", "item_scores": {}}],
            {"ann_0001": {"pair_id": "x", "condition": "clean"}},
        )
