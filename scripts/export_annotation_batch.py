"""Kör, tabakalı insan hakem annotation formu üretir."""

from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from empathy_bench.eas import ITEM_IDS  # noqa: E402
from empathy_bench.human_eval import (  # noqa: E402
    DEFAULT_SAMPLE_SIZE,
    DEFAULT_SEED,
    build_annotation_form,
)


def _read_jsonl(path: Path) -> list[dict]:
    rows: list[dict] = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            rows.append(json.loads(line))
    return rows


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--dataset",
        type=Path,
        default=ROOT / "data" / "gercekci_cagri_ciftleri_v2.jsonl",
    )
    parser.add_argument("--out-dir", type=Path, default=ROOT / "annotations" / "v2")
    parser.add_argument("--n", type=int, default=DEFAULT_SAMPLE_SIZE)
    parser.add_argument("--seed", type=int, default=DEFAULT_SEED)
    args = parser.parse_args()

    rows = _read_jsonl(args.dataset)
    form_rows, key = build_annotation_form(rows, n=args.n, seed=args.seed)
    args.out_dir.mkdir(parents=True, exist_ok=True)

    jsonl_path = args.out_dir / "annotasyon_formu.jsonl"
    with jsonl_path.open("w", encoding="utf-8", newline="\n") as handle:
        for row in form_rows:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")

    csv_path = args.out_dir / "annotasyon_formu.csv"
    fieldnames = [
        "annotation_id",
        "transcript",
        *ITEM_IDS,
        "annotator_id",
        "notes",
        "confidence",
        "valid_for_inference",
    ]
    with csv_path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        for row in form_rows:
            flat = {
                "annotation_id": row["annotation_id"],
                "transcript": row["transcript"],
                "annotator_id": "",
                "notes": "",
                "confidence": "",
                "valid_for_inference": "false",
            }
            for item_id in ITEM_IDS:
                flat[item_id] = ""
            writer.writerow(flat)

    key_payload = {
        "version": "insan_hakem_anahtari_v2",
        "created_with": "scripts/export_annotation_batch.py",
        "dataset": str(args.dataset.relative_to(ROOT)).replace("\\", "/")
        if args.dataset.is_relative_to(ROOT)
        else args.dataset.name,
        "n": len(form_rows),
        "seed": args.seed,
        "blind_form": True,
        "valid_for_inference": False,
        "human_validation": False,
        "key": key,
    }
    key_path = args.out_dir / "kor_anahtar.json"
    key_path.write_text(
        json.dumps(key_payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
        newline="\n",
    )

    guidance = """# İnsan Hakem Yönergesi (v2 pilot)

> **Bayrak:** `valid_for_inference: false` · `human_validation: false`

Bu form, EAS-T v2 (`rubrics/eas_t_transcript_v2.json`) ile çağrı transkriptlerini
empati boyutunda puanlamak için hazırlanmıştır. Form **kördür**: transkriptin
temiz mi yoksa kusurlu mu olduğu, kusur türü ve model puanı hakeme gösterilmez.

## Yöntem

1. Her transkripti bağımsız okuyun. Diğer transkriptlere bakarak karşılaştırma
   yapmayın; her çağrıyı kendi kanıtıyla değerlendirin.
2. 13 maddenin tamamını 1-5 arası tam sayı olarak puanlayın. Ters madde yoktur.
3. Transkript otomatik konuşma tanıma (ASR) çıktısı olabilir. İmla, noktalama,
   büyük/küçük harf, dolgu sözcükleri ve küçük sözcük sırası hataları puanı
   düşürmemelidir; anlamı ve sözlü edimi değerlendirin.
4. Müşterinin sözünü kesme, konuşma alanı bırakmama veya uzun monolog kurma
   varsa ilgili SI ve CB maddelerinde en fazla 2 puan verin. Tekrarlı ve domine
   edici monologda 1 puana inebilirsiniz.
5. 4-5 puan için müşteriye konuşma alanı bırakma ve aktif dinleme kanıtı arayın.
6. Boş teselli, abartılı vaat veya ezberlenmiş nezaket ifadeleri tek başına
   yüksek puan getirmez.
7. Emin olamadığınız durumlarda `notes` alanına gerekçenizi yazın ve
   `confidence` alanını düşük işaretleyin.

## Doldurulacak alanlar

- `item_01` ... `item_13`: 1-5 arası tam sayı.
- `annotator_id`: hakem kodu.
- `notes`: kısa gerekçe veya gözlem.
- `confidence`: düşük / orta / yüksek.

Anahtar dosyası (`kor_anahtar.json`) form dağıtımına dahil edilmez ve hakemlerle
paylaşılmaz. Pilot analiz `scripts/evaluate_human_agreement.py` ile yapılır.
Bu süreç tamamlanmadan `valid_for_inference: false` bayrağı kaldırılmaz.
"""
    guidance_path = args.out_dir / "hakem_yondergesi.md"
    guidance_path.write_text(guidance, encoding="utf-8", newline="\n")

    print(
        json.dumps(
            {
                "n": len(form_rows),
                "out_dir": str(args.out_dir),
                "files": [
                    jsonl_path.name,
                    csv_path.name,
                    key_path.name,
                    guidance_path.name,
                ],
                "valid_for_inference": False,
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
