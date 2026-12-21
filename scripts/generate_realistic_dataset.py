"""Gerçekçi, yarı-sentetik Türkçe çağrı çiftlerini deterministik olarak üretir."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from empathy_bench.realistic_data import (  # noqa: E402
    build_manifest,
    build_pairs,
    load_case_seeds,
    pair_rows,
    write_dataset,
)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=2026)
    parser.add_argument(
        "--seeds",
        type=Path,
        default=ROOT / "data" / "seeds" / "v2_case_seeds.jsonl",
        help="PII maskeli yerel vaka tohumları (JSONL).",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=ROOT / "data" / "gercekci_cagri_ciftleri_v2.jsonl",
    )
    parser.add_argument(
        "--manifest",
        type=Path,
        default=ROOT / "data" / "gercekci_cagri_ciftleri_v2_manifest.json",
    )
    args = parser.parse_args()

    seeds = load_case_seeds(args.seeds)
    pairs = build_pairs(seeds, seed=args.seed)
    rows = pair_rows(pairs)
    write_dataset(rows, args.out)
    manifest = build_manifest(rows, seed=args.seed)
    args.manifest.parent.mkdir(parents=True, exist_ok=True)
    args.manifest.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    print(json.dumps(manifest, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
