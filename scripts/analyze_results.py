"""Satır düzeyi sonuçlardan özet, tablo ve çift analizi üretir."""

from __future__ import annotations

import argparse
import json
import sys
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from empathy_bench.data import DEFECT_LABELS_TR  # noqa: E402
from empathy_bench.scoring import pairwise_detection, summarize_all  # noqa: E402


def load_jsonl(path: Path) -> list[dict]:
    if not path.exists():
        return []
    return [
        json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()
    ]


def write_jsonl(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")


def pct(value: float | None) -> str:
    return "-" if value is None else f"{value * 100:.1f}%"


def num(value: float | None, digits: int = 2) -> str:
    return "-" if value is None else f"{value:.{digits}f}"


def build_markdown(
    summary: dict[str, Any],
    status: dict[str, Any],
    config: dict[str, Any],
) -> str:
    model_labels = {model["key"]: model["label"] for model in config["models"]}
    model_by_key = {model["key"]: model for model in config["models"]}
    semi_synthetic = bool(summary.get("dataset", {}).get("semi_synthetic"))
    defect_labels = summary.get("dataset", {}).get("defect_labels_tr") or DEFECT_LABELS_TR
    version_label = "v0.2.0" if semi_synthetic else "v0.1.0"
    version_note = (
        "güncel yarı-sentetik karşılaştırma"
        if semi_synthetic
        else "tarihsel sentetik karşılaştırma"
    )
    dataset_version = summary.get("dataset", {}).get("version", "-")
    rubric_version = summary.get("rubric", {}).get("version", "-")
    schema = summary.get("schema", "-")
    summary_status = summary.get("status", "-")
    if semi_synthetic:
        title = "Empati Ölçüm Sonuçları – Güncel Çalışma (Aralık 2026)"
        intro = (
            "Bu tablolar, dört modelin 60 temiz/empati kusurlu çağrı çiftindeki "
            "(120 çağrı) empati puanlarını karşılaştırır. Her çiftte aynı çağrının "
            "temiz ve empati kusuru verilmiş sürümü bulunur; temiz sürümün daha "
            "yüksek puan alması beklenir. Dört model de 60/60 çiftte ve beş kusur "
            "türünün her birinde 12/12 çiftte temiz sürüme daha yüksek puan verdi; "
            "bu bir doğruluk/başarı oranı değildir, kural gereği eklenen belirgin "
            "kusurlar nedeniyle tavan etkisi beklenir. Ortalama puan farkı 13-65 "
            "ölçeğinde 11,05–20,77 puan aralığındadır. Puanlar EAS-T v2 rubriğiyle "
            "üretilmiştir ve yalnızca bu yarı-sentetik/kurgusal karşılaştırmayı "
            "anlatır."
        )
    else:
        title = "Arşiv: Empati Ölçüm Sonuçları – İlk Pilot Çalışma (Aralık 2026)"
        intro = (
            "Bu tablolar, önceki pilot çalışmada iki yedek modelin 60 sentetik "
            "temiz/empati kusurlu çağrı çiftindeki empati puanlarını karşılaştırır. "
            "Her çiftte aynı çağrının temiz ve empati kusuru verilmiş sürümü "
            "bulunur; temiz sürümün daha yüksek puan alması beklenir. Puanlar EAS-T "
            "rubriğinin ilk sürümüyle üretilmiştir ve yalnızca bu sentetik "
            "karşılaştırmayı anlatır."
        )
    lines: list[str] = []
    lines.append(f"# {title}")
    lines.append("")
    lines.append(f"*Sürüm: `{version_label}` ({version_note})*")
    lines.append("")
    lines.append("## Bu tablo ne anlatıyor?")
    lines.append("")
    lines.append(intro)
    lines.append("")
    lines.append(
        "Bu sonuçlar tanımlayıcıdır: insan hakem doğrulaması yoktur ve gerçek çağrı "
        "merkezi performansı olarak okunamaz."
    )
    lines.append("")

    lines.append("## İstenen dört modelin erişim durumu")
    lines.append("")
    lines.append("| Anahtar | Model | Rol | Durum | Tamamlanan | Not |")
    lines.append("|---|---|---|---|---:|---|")
    models_status = status.get("models", {})
    for key in config["requested"]:
        entry = models_status.get(key, {})
        meta = model_by_key[key]
        note = entry.get("note_tr", "") or "-"
        lines.append(
            f"| `{key}` | {model_labels.get(key, key)} | "
            f"{entry.get('role', meta['role'])} | "
            f"`{entry.get('status', 'çalıştırılmadı')}` | "
            f"{entry.get('completed_tasks', 0)}/{entry.get('total_tasks', 0)} | {note} |"
        )
    lines.append("")
    if config.get("fallbacks") and not semi_synthetic:
        lines.append("## Erişilebilir yedek modeller")
        lines.append("")
        lines.append("| Anahtar | Model | Rol | Durum | Tamamlanan | Yerine |")
        lines.append("|---|---|---|---|---:|---|")
        for key in config["fallbacks"]:
            entry = models_status.get(key, {})
            meta = model_by_key[key]
            lines.append(
                f"| `{key}` | {model_labels.get(key, key)} | "
                f"{entry.get('role', meta['role'])} | "
                f"`{entry.get('status', 'çalıştırılmadı')}` | "
                f"{entry.get('completed_tasks', 0)}/{entry.get('total_tasks', 0)} | "
                f"{entry.get('fallback_for', meta.get('fallback_for') or '-')} |"
            )
        lines.append("")

    lines.append("## Model karşılaştırması (EAS-T toplam puanı, 13-65)")
    lines.append("")
    if semi_synthetic:
        lines.append(
            "| Model | Rol | Çağrı | Temiz sürüme daha yüksek puan | Oran (yön farkı) | "
            "%95 Wilson GA | Temiz ort. | Kusurlu ort. | Ort. fark | "
            "Normalize fark (0-100) | Fark %95 GA |"
        )
    else:
        lines.append(
            "| Model | Rol | Çağrı | Algılanan çift | Oran | %95 Wilson GA | "
            "Temiz ort. | Kusurlu ort. | Ort. fark | Normalize fark (0-100) | "
            "Fark %95 GA |"
        )
    lines.append("|---|---|---:|---:|---:|---|---:|---:|---:|---:|---|")
    for model in summary["by_model"].values():
        ci = model.get("wilson_95") or [None, None]
        dci = model.get("delta_total_bootstrap_95") or [None, None]
        ci_text = f"{pct(ci[0])}–{pct(ci[1])}" if ci[0] is not None else "-"
        dci_text = f"{num(dci[0])}–{num(dci[1])}" if dci[0] is not None else "-"
        lines.append(
            f"| {model['label']} | {model['role']} | {model['n_calls']} | "
            f"{model['detected']}/{model['n_pairs']} | {pct(model['detection_rate'])} | "
            f"{ci_text} | {num(model['mean_clean_total'])} | "
            f"{num(model['mean_defect_total'])} | {num(model['mean_delta_total'])} | "
            f"{num(model['mean_delta_normalized_100'])} | {dci_text} |"
        )
    lines.append("")

    lines.append(
        "## Kusur türüne göre puan ayrımı" if semi_synthetic else "## Kusur türüne göre algılama"
    )
    lines.append("")
    header = (
        "| Model | "
        + " | ".join(f"{defect_labels.get(defect, defect)}" for defect in DEFECT_LABELS_TR)
        + " |"
    )
    lines.append(header)
    lines.append("|---|" + "---|" * len(DEFECT_LABELS_TR))
    for model in summary["by_model"].values():
        cells = []
        for defect in DEFECT_LABELS_TR:
            item = model["by_defect"].get(defect)
            if item:
                cells.append(
                    f"{item['detected']}/{item['n_pairs']} ({pct(item['detection_rate'])})"
                )
            else:
                cells.append("-")
        lines.append(f"| {model['label']} | " + " | ".join(cells) + " |")
    lines.append("")

    lines.append("## Alt ölçek ortalamaları")
    lines.append("")
    lines.append("| Model | Alt ölçek | Temiz ort. | Kusurlu ort. | Ort. fark |")
    lines.append("|---|---|---:|---:|---:|")
    for model in summary["by_model"].values():
        for subscale, item in model["by_subscale"].items():
            lines.append(
                f"| {model['label']} | {subscale} – {item['name_tr']} | "
                f"{num(item['mean_clean'])} | {num(item['mean_defect'])} | "
                f"{num(item['mean_delta'])} |"
            )
    lines.append("")

    lines.append("## Teknik ayrıntılar")
    lines.append("")
    if semi_synthetic:
        lines.append(
            "> **Uyarı:** `valid_for_inference: false` (akademik çıkarım için "
            "doğrulanmamış). Bu tablolar yarı-sentetik, kurallı gri alan kusur "
            "enjeksiyonlu çağrı çiftleriyle ve EAS-T v2 ile üretilmiştir; gerçek "
            "çağrı performansı veya insan hakem doğrulaması değildir."
        )
    else:
        lines.append(
            "> **Uyarı:** `valid_for_inference: false` (akademik çıkarım için "
            "doğrulanmamış). Bu tablolar sentetik kontrollü kusurlarla ve EAS-T "
            "transkript uyarlamasıyla üretilmiştir; gerçek çağrı performansı veya "
            "insan hakem doğrulaması değildir."
        )
    lines.append("")
    lines.append(f"- Sürüm: `{version_label}` ({version_note})")
    lines.append(f"- Veri kümesi: `{dataset_version}` · Rubrik: `{rubric_version}`")
    lines.append(f"- Özet şeması: `{schema}` · Durum: `{summary_status}`")
    lines.append(f"- Üretim zamanı (UTC): {summary['generated_at']}")
    lines.append(
        f"- Çift sayısı: {summary['n_pairs']} / çağrı sayısı: {summary['dataset']['n_calls']}"
    )
    lines.append(f"- Çalıştırılan model sayısı: {summary['n_models']}")
    lines.append("")
    if semi_synthetic and config.get("fallbacks"):
        lines.append("### Çalıştırılmayan modeller (teknik kayıt)")
        lines.append("")
        lines.append("| Anahtar | Model | Rol | Durum | Tamamlanan | Yerine |")
        lines.append("|---|---|---|---|---:|---|")
        for key in config["fallbacks"]:
            entry = models_status.get(key, {})
            meta = model_by_key[key]
            lines.append(
                f"| `{key}` | {model_labels.get(key, key)} | "
                f"{entry.get('role', meta['role'])} | "
                f"`{entry.get('status', 'çalıştırılmadı')}` | "
                f"{entry.get('completed_tasks', 0)}/{entry.get('total_tasks', 0)} | "
                f"{entry.get('fallback_for', meta.get('fallback_for') or '-')} |"
            )
        lines.append("")
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--rows",
        type=Path,
        default=ROOT / "docs" / "results" / "satir_duzeyi_v0.1.0.jsonl",
    )
    parser.add_argument(
        "--status",
        type=Path,
        default=ROOT / "docs" / "results" / "model_durumu_v0.1.0.json",
    )
    parser.add_argument(
        "--config",
        type=Path,
        default=ROOT / "configs" / "models.json",
    )
    parser.add_argument(
        "--dataset-manifest",
        type=Path,
        default=ROOT / "data" / "sentetik_cagri_ciftleri_v1_manifest.json",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=ROOT / "docs" / "results" / "ozet_v0.1.0.json",
    )
    parser.add_argument(
        "--pairwise-out",
        type=Path,
        default=ROOT / "docs" / "results" / "cift_analizi_v0.1.0.jsonl",
    )
    parser.add_argument(
        "--markdown-out",
        type=Path,
        default=ROOT / "docs" / "sonuclar" / "otomatik_ozet.md",
    )
    args = parser.parse_args()

    rows = load_jsonl(args.rows)
    if not rows:
        raise SystemExit(f"Satır düzeyi sonuç bulunamadı: {args.rows}")
    config = json.loads(args.config.read_text(encoding="utf-8"))
    status = (
        json.loads(args.status.read_text(encoding="utf-8"))
        if args.status.exists()
        else {"models": {}}
    )
    manifest = (
        json.loads(args.dataset_manifest.read_text(encoding="utf-8"))
        if args.dataset_manifest.exists()
        else {}
    )
    model_meta = {model["key"]: model for model in config["models"]}
    result = summarize_all(rows, model_meta=model_meta)

    executed_models = sorted(result["by_model"])
    unavailable_models = []
    for key in config["requested"]:
        entry = status.get("models", {}).get(key, {})
        if entry.get("status") not in {"completed", "partial"} or key not in result["by_model"]:
            unavailable_models.append(
                {
                    "key": key,
                    "label": model_meta[key]["label"],
                    "role": model_meta[key]["role"],
                    "status": entry.get("status", "not_run"),
                    "reason_code": entry.get("reason_code", ""),
                    "note_tr": entry.get("note_tr", ""),
                }
            )

    semi_synthetic = bool(manifest.get("semi_synthetic"))
    rubric_version = "eas_t_transcript_v2" if semi_synthetic else "eas_t_transcript_v1"
    rubric_status = (
        "v2 altyapı sürümü; psikometrik doğrulaması ve insan hakem doğrulaması yapılmamıştır"
        if semi_synthetic
        else "transkript uyarlaması; psikometrik doğrulaması yok"
    )
    summary_status = "yarisentetik_karsilastirma" if semi_synthetic else "sentetik_karsilastirma"
    schema = "tr_empathy_bench_ozet_v2" if semi_synthetic else "tr_empathy_bench_ozet_v1"
    requested_done = [key for key in config["requested"] if key in result["by_model"]]
    requested_missing = [key for key in config["requested"] if key not in result["by_model"]]
    fallback_done = [key for key in config.get("fallbacks", []) if key in result["by_model"]]
    if semi_synthetic:
        if not requested_missing and not fallback_done:
            executed_note = (
                f"Sonuçlar, istenen {len(requested_done)} modelin "
                f"({', '.join(model_meta[key]['label'] for key in requested_done)}) "
                f"tamamladığı {result['n_rows']} satırlık tanımlayıcı çalıştırmaya dayanır; "
                "yedek model çalıştırılmamıştır."
            )
        else:
            executed_note = "Sonuçlar yalnızca çalıştırılan modeller için geçerlidir."
        caveat_tr = (
            "Tüm sonuçlar yarı-sentetik, kurallı gri alan kusur enjeksiyonlu Türkçe çağrı "
            "çiftlerine ve EAS-T v2'ye dayanır. İnsan hakem doğrulaması yoktur; gerçek çağrı "
            "merkezi performansı, psikometrik geçerlik veya genellenebilirlik iddiası taşımaz. "
            + executed_note
        )
    else:
        if requested_missing and not requested_done and fallback_done:
            executed_note = (
                "İstenen modellerin tamamı "
                f"({', '.join(model_meta[key]['label'] for key in requested_missing)}) "
                "kota/erişim engeli nedeniyle çalıştırılamamıştır; sonuçlar yalnızca "
                "erişilebilen yedek modeller "
                f"({', '.join(model_meta[key]['label'] for key in fallback_done)}) içindir."
            )
        elif requested_missing:
            executed_note = (
                "İstenen modellerden bir kısmı kota/erişim engeli nedeniyle "
                "çalıştırılamamıştır; sonuçlar yalnızca çalıştırılabilen modeller için geçerlidir."
            )
        else:
            executed_note = "Sonuçlar istenen modellerin tamamı için geçerlidir."
        caveat_tr = (
            "Tüm sonuçlar sentetik, kontrollü kusurlu Türkçe çağrı çiftlerine ve "
            "EAS-T transkript uyarlamasına dayanır. İnsan hakem doğrulaması yoktur; "
            "gerçek çağrı merkezi performansı, psikometrik geçerlik veya genellenebilirlik "
            "iddiası taşımaz. " + executed_note
        )
    summary: dict[str, Any] = {
        "schema": schema,
        "generated_at": datetime.now(UTC).replace(microsecond=0).isoformat(),
        "status": summary_status,
        "valid_for_inference": False,
        "n_pairs": result["n_pairs"],
        "n_rows": result["n_rows"],
        "n_models": result["n_models"],
        "dataset": manifest,
        "rubric": {
            "version": rubric_version,
            "based_on": "Empati Değerlendirme Ölçeği (Malakcıoğlu, 2022)",
            "doi": "10.14744/nci.2022.55649",
            "pmc": "PMC9514084",
            "status": rubric_status,
            "valid_for_inference": False,
            "items": 13,
            "scale": "1-5 Likert, ters madde yok",
            "total_formula": "13 maddenin toplamı (13-65)",
            "subscales": {
                "SI": "Sosyal Etkileşim (4 madde)",
                "CB": "Bilişsel Davranış (5 madde)",
                "EI": "Duygusal Özdeşim (4 madde)",
            },
        },
        "requested_models": config["requested"],
        "fallback_models": config.get("fallbacks", []),
        "executed_models": executed_models,
        "unavailable_requested_models": unavailable_models,
        "model_status": status.get("models", {}),
        "method": {
            "detection_rule": (
                "Aynı çiftte temiz çağrı EAS-T toplam puanı, kusurlu çağrı EAS-T toplam "
                "puanından büyükse temiz sürüme daha yüksek puan verilmiş sayılır "
                "(fark > 0); bu bir doğruluk veya başarı oranı değildir. Ek eşikler: "
                "fark >= 0.5 ve fark >= 1.0."
            ),
            "ci": (
                "Yön farkı oranları için Wilson %95 güven aralığı; ortalama farklar için "
                "2000 tekrarlı bootstrap %95 GA."
            ),
            "interval": "Çift düzeyinde karşılaştırma; aynı senaryoda temiz ve kusurlu çağrı.",
        },
        "model_disagreement": result["model_disagreement"],
        "by_model": result["by_model"],
        "caveat_tr": caveat_tr,
    }
    args.out.write_text(
        json.dumps(summary, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    pairwise = pairwise_detection(rows)
    write_jsonl(args.pairwise_out, pairwise)
    args.markdown_out.parent.mkdir(parents=True, exist_ok=True)
    args.markdown_out.write_text(
        build_markdown(summary, status, config),
        encoding="utf-8",
        newline="\n",
    )
    print(f"Özet yazıldı: {args.out}")
    print(f"Çift analizi yazıldı: {args.pairwise_out}")
    print(f"Markdown tablolar yazıldı: {args.markdown_out}")
    print("Çalıştırılan modeller:", ", ".join(executed_models))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
