"""Sentetik temiz/empati kusurlu çağrı çiftlerini üretir."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from empathy_bench.data import build_manifest, build_pairs, pair_rows, write_dataset  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--n-pairs", type=int, default=60)
    parser.add_argument("--seed", type=int, default=2026)
    parser.add_argument(
        "--scenarios",
        default="",
        help="Virgülle ayrılmış senaryo anahtarları; boşsa 12 senaryonun tamamı kullanılır.",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=ROOT / "data" / "sentetik_cagri_ciftleri_v1.jsonl",
    )
    parser.add_argument(
        "--manifest",
        type=Path,
        default=ROOT / "data" / "sentetik_cagri_ciftleri_v1_manifest.json",
    )
    args = parser.parse_args()

    from empathy_bench.data import SCENARIO_KEYS

    selected_scenarios = (
        tuple(part.strip() for part in args.scenarios.split(",") if part.strip())
        if args.scenarios
        else SCENARIO_KEYS
    )
    pairs = build_pairs(
        n_pairs=args.n_pairs,
        seed=args.seed,
        scenarios=selected_scenarios,
    )
    rows = pair_rows(pairs)
    write_dataset(rows, args.out)
    manifest = build_manifest(rows, seed=args.seed)
    args.manifest.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    print(json.dumps(manifest, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
