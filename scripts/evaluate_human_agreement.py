"""Hakem uyumu ve model-hakem korelasyonunu hesaplar; model çağrısı yapmaz."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from empathy_bench.human_eval import evaluate_agreement  # noqa: E402


def _read_jsonl(path: Path) -> list[dict]:
    return [
        json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()
    ]


def _load_model_scores(path: Path) -> dict[tuple[str, str], float]:
    scores: dict[tuple[str, str], float] = {}
    for row in _read_jsonl(path):
        pair_id = str(row.get("pair_id", ""))
        condition = str(row.get("condition", ""))
        total = row.get("total", row.get("total_score", row.get("eas_t_total")))
        if pair_id and condition and total is not None:
            scores[(pair_id, condition)] = float(total)
    return scores


def _annotations_markdown(result: dict) -> str:
    alpha = result["krippendorff_alpha_ordinal"]
    kappa = result["cohen_kappa"]
    spearman = result["spearman_model_human"]
    spearman_line = "—"
    if spearman is not None:
        spearman_line = f"rho = {spearman['rho']} (p = {spearman['p_value']}, n = {spearman['n']})"
    lines = [
        "# İnsan Hakem Uyumu (v2 pilot)",
        "",
        "> `valid_for_inference: false` · Bu çıktı pilot niteliğindedir ve tek başına "
        "kullanım bayrağını kaldırmaz.",
        "",
        "| Metrik | Değer | Ön eşik |",
        "|---|---:|---:|",
        f"| Krippendorff alfası (sıralı, genel) | {alpha['overall']} | {alpha['threshold']} |",
        f"| Cohen kappası (madde ortalaması) | {kappa['mean_by_item']} | {kappa['threshold']} |",
        f"| Toplam puan bantlı kappa | {kappa['binned_total_mean']} | — |",
        f"| Spearman (hakem–model) | {spearman_line} | 0.70 |",
        "",
        f"- Annotation sayısı: {result['n_annotations']}",
        f"- Hakem sayısı: {result['n_annotators']}",
        f"- Atlanan satır: {result['n_skipped_rows']}",
        f"- Eşikler: `{json.dumps(result['thresholds_met'], ensure_ascii=False)}`",
        "",
        f"> {result['warning_tr']}",
        "",
    ]
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--annotations", type=Path, required=True)
    parser.add_argument("--key", type=Path, required=True)
    parser.add_argument("--model-results", type=Path, default=None)
    parser.add_argument(
        "--out",
        type=Path,
        default=ROOT / "docs" / "results" / "insan_hakem_uyumu_v0.2.0.json",
    )
    args = parser.parse_args()

    annotation_rows = _read_jsonl(args.annotations)
    key_payload = json.loads(args.key.read_text(encoding="utf-8"))
    key = key_payload.get("key", key_payload)
    model_scores = _load_model_scores(args.model_results) if args.model_results else None
    result = evaluate_agreement(annotation_rows, key, model_scores=model_scores)

    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(
        json.dumps(result, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    markdown_path = args.out.with_suffix(".md")
    markdown_path.write_text(_annotations_markdown(result), encoding="utf-8", newline="\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
