# ruff: noqa: E501
"""Özet JSON'dan Türkçe, çevrimdışı çalışan statik HTML panosu üretir."""

from __future__ import annotations

import argparse
import html
import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
REPO_URL = "https://github.com/alikula37/tr-empathy-bench"


def esc(value: Any) -> str:
    return html.escape(str(value), quote=True)


def pct(value: float | None, digits: int = 1) -> str:
    return "-" if value is None else f"{value * 100:.{digits}f}%"


def num(value: float | None, digits: int = 2) -> str:
    return "-" if value is None else f"{value:.{digits}f}"


def ci_text(ci: list[float] | None, formatter=pct) -> str:
    if not ci or ci[0] is None:
        return "-"
    return f"{formatter(ci[0])}–{formatter(ci[1])}"


def render_status_tables(
    summary: dict[str, Any], status: dict[str, Any], config: dict[str, Any]
) -> str:
    labels = {model["key"]: model for model in config["models"]}
    model_status = status.get("models", {})
    requested_rows = []
    for key in config["requested"]:
        meta = labels[key]
        entry = model_status.get(key, {})
        requested_rows.append(
            "<tr>"
            f"<td><code>{esc(key)}</code></td>"
            f"<td>{esc(meta['label'])}</td>"
            f"<td>{esc(meta['role'])}</td>"
            f"<td><span class='badge badge-unavailable'>{esc(entry.get('status', 'çalıştırılmadı'))}</span></td>"
            f"<td class='num'>{entry.get('completed_tasks', 0)}/{entry.get('total_tasks', 0)}</td>"
            f"<td>{esc(entry.get('note_tr') or '-')}</td>"
            "</tr>"
        )
    fallback_rows = []
    for key in config.get("fallbacks", []):
        meta = labels[key]
        entry = model_status.get(key, {})
        status_value = entry.get("status", "çalıştırılmadı")
        badge = "badge-ok" if status_value == "completed" else "badge-unavailable"
        fallback_rows.append(
            "<tr>"
            f"<td><code>{esc(key)}</code></td>"
            f"<td>{esc(meta['label'])}</td>"
            f"<td>{esc(entry.get('role', meta['role']))}</td>"
            f"<td><span class='badge {badge}'>{esc(status_value)}</span></td>"
            f"<td class='num'>{entry.get('completed_tasks', 0)}/{entry.get('total_tasks', 0)}</td>"
            f"<td>{esc(meta.get('fallback_for') or '-')}</td>"
            "</tr>"
        )
    return f"""
    <section id="erisim">
      <h2>Model erişim durumu</h2>
      <p class="muted">İstenen dört model birer deneme çağrısıyla sınandı. Kota/erişim engeli
      nedeniyle çalıştırılamayanlar aşağıda açıkça işaretlendi; sonuçlar yalnızca
      çalıştırılabilen yedek modeller için raporlanır.</p>
      <div class="table-wrap">
      <table>
        <caption>İstenen modeller</caption>
        <thead><tr><th>Anahtar</th><th>Model</th><th>Rol</th><th>Durum</th><th>Tamamlanan</th><th>Not</th></tr></thead>
        <tbody>{"".join(requested_rows)}</tbody>
      </table>
      </div>
      <div class="table-wrap">
      <table>
        <caption>Erişilebilir yedek modeller</caption>
        <thead><tr><th>Anahtar</th><th>Model</th><th>Rol</th><th>Durum</th><th>Tamamlanan</th><th>Yerine</th></tr></thead>
        <tbody>{"".join(fallback_rows)}</tbody>
      </table>
      </div>
    </section>
    """


def render_model_table(summary: dict[str, Any]) -> str:
    rows = []
    for model in summary["by_model"].values():
        rows.append(
            "<tr>"
            f"<td><strong>{esc(model['label'])}</strong><br><code>{esc(model.get('provider_id', ''))}/{esc(model.get('model_id', ''))}</code></td>"
            f"<td>{esc(model.get('role', '-'))}</td>"
            f"<td class='num'>{model['n_calls']}</td>"
            f"<td class='num'>{model['detected']}/{model['n_pairs']}</td>"
            f"<td class='num'><strong>{pct(model['detection_rate'])}</strong><br><span class='muted'>{ci_text(model.get('wilson_95'))}</span></td>"
            f"<td class='num'>{num(model['mean_clean_total'])}</td>"
            f"<td class='num'>{num(model['mean_defect_total'])}</td>"
            f"<td class='num'><strong>{num(model['mean_delta_total'])}</strong></td>"
            f"<td class='num'>{num(model['mean_delta_normalized_100'])}<br><span class='muted'>{ci_text(model.get('delta_total_bootstrap_95'), num)}</span></td>"
            "</tr>"
        )
    return f"""
    <section id="karsilastirma">
      <h2>Model karşılaştırması</h2>
      <p class="muted">Algılama kuralı: aynı çiftte temiz çağrının EAS-T toplam puanı, kusurlu
      çağrının toplamından büyükse kusur algılanmış sayılır (fark &gt; 0). Parantez içi
      değerler Wilson %95 güven aralığı (algılama) ve 2000 tekrarlı bootstrap %95 güven
      aralığıdır (fark).</p>
      <div class="table-wrap">
      <table>
        <thead><tr>
          <th>Model</th><th>Rol</th><th>Çağrı</th><th>Algılanan çift</th><th>Algılama oranı</th>
          <th>Temiz ort. (13-65)</th><th>Kusurlu ort. (13-65)</th><th>Ort. fark</th>
          <th>Normalize fark (0-100) / GA</th>
        </tr></thead>
        <tbody>{"".join(rows)}</tbody>
      </table>
      </div>
    </section>
    """


def render_defect_chart(summary: dict[str, Any]) -> str:
    defect_names = {
        "missing_empathy": "Empati ifadelerinin kaldırılması",
        "dismissive_tone": "Küçümseyen / duyarsız ton",
        "empty_reassurance": "İçi boş teselli / abartılı vaat",
        "premature_close": "Erken kapatma",
        "overtalk": "Aşırı konuşma / müşteriyi dinlememe",
    }
    blocks = []
    for model in summary["by_model"].values():
        bars = []
        for defect, name_tr in defect_names.items():
            item = model["by_defect"].get(defect)
            if not item:
                continue
            rate = item["detection_rate"] or 0.0
            bars.append(
                "<div class='bar-row'>"
                f"<div class='bar-label'>{esc(name_tr)}</div>"
                f"<div class='bar-track'><div class='bar-fill' style='width:{rate * 100:.1f}%'></div></div>"
                f"<div class='bar-value'>{item['detected']}/{item['n_pairs']} · {pct(item['detection_rate'])}</div>"
                "</div>"
            )
        blocks.append(
            f"<div class='chart-card'><h3>{esc(model['label'])}</h3>{''.join(bars)}</div>"
        )
    return f"""
    <section id="kusurlar">
      <h2>Kusur türüne göre algılama</h2>
      <div class="chart-grid">{"".join(blocks)}</div>
    </section>
    """


def render_subscales(summary: dict[str, Any]) -> str:
    rows = []
    for model in summary["by_model"].values():
        for subscale, item in model["by_subscale"].items():
            rows.append(
                "<tr>"
                f"<td>{esc(model['label'])}</td>"
                f"<td>{esc(subscale)} – {esc(item['name_tr'])}</td>"
                f"<td class='num'>{num(item['mean_clean'])}</td>"
                f"<td class='num'>{num(item['mean_defect'])}</td>"
                f"<td class='num'>{num(item['mean_delta'])}</td>"
                "</tr>"
            )
    rows_html = "".join(rows)
    item_blocks = []
    for model in summary["by_model"].values():
        item_rows = []
        for item_id, item in model["by_item"].items():
            item_rows.append(
                "<tr>"
                f"<td><code>{esc(item_id)}</code></td>"
                f"<td class='num'>{num(item['mean_clean'])}</td>"
                f"<td class='num'>{num(item['mean_defect'])}</td>"
                f"<td class='num'>{num(item['mean_delta'])}</td>"
                "</tr>"
            )
        item_blocks.append(
            f"<details><summary>{esc(model['label'])} – 13 madde ortalaması</summary>"
            "<div class='table-wrap'><table><thead><tr><th>Madde</th><th>Temiz ort.</th>"
            "<th>Kusurlu ort.</th><th>Ort. fark</th></tr></thead>"
            f"<tbody>{''.join(item_rows)}</tbody></table></div></details>"
        )
    return f"""
    <section id="alt-olcekler">
      <h2>Alt ölçek ve madde düzeyi</h2>
      <div class="table-wrap">
      <table>
        <thead><tr><th>Model</th><th>Alt ölçek</th><th>Temiz ort.</th><th>Kusurlu ort.</th><th>Ort. fark</th></tr></thead>
        <tbody>{rows_html}</tbody>
      </table>
      </div>
      {"".join(item_blocks)}
    </section>
    """


def render_dashboard(
    summary: dict[str, Any],
    status: dict[str, Any],
    config: dict[str, Any],
) -> str:
    meta = summary.get("dataset", {})
    kpis = [
        ("Çift", str(summary["n_pairs"])),
        ("Çağrı / model", str(meta.get("n_calls", "-"))),
        ("Çalıştırılan model", str(summary["n_models"])),
        ("İstenen model", str(len(summary["requested_models"]))),
    ]
    kpi_html = "".join(
        f"<div class='kpi'><div class='kpi-value'>{esc(value)}</div><div class='kpi-label'>{esc(label)}</div></div>"
        for label, value in kpis
    )
    executed_html = "".join(
        f"<li>{esc(model['label'])} (<code>{esc(model.get('provider_id', ''))}/{esc(model.get('model_id', ''))}</code>)</li>"
        for model in summary["by_model"].values()
    )
    unavailable_html = ""
    if summary["unavailable_requested_models"]:
        unavailable_html = (
            "<p class='muted'>Çalıştırılamayan istenen modeller: "
            + ", ".join(
                f"{esc(item['label'])} ({esc(item['status'])})"
                for item in summary["unavailable_requested_models"]
            )
            + ".</p>"
        )
    return f"""<!doctype html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>EAS-T Empati Ölçüm Panosu · tr-empathy-bench</title>
<style>
:root {{
  --bg: #f5f7fb; --panel: #ffffff; --ink: #18202e; --muted: #5c6778;
  --line: #dce2ec; --accent: #2b5dab; --accent-soft: #e8f0fc;
  --ok: #1f7a4d; --ok-bg: #e4f5ec; --warn: #8a3b12; --warn-bg: #fdeee4;
}}
* {{ box-sizing: border-box; }}
body {{ margin: 0; font-family: "Segoe UI", system-ui, sans-serif; background: var(--bg); color: var(--ink); line-height: 1.55; }}
header {{ background: var(--panel); border-bottom: 1px solid var(--line); padding: 28px 24px 18px; }}
header .inner, main {{ max-width: 1180px; margin: 0 auto; }}
h1 {{ margin: 0 0 6px; font-size: 1.9rem; }}
h2 {{ margin: 0 0 10px; font-size: 1.35rem; }}
h3 {{ margin: 0 0 12px; font-size: 1.05rem; }}
.subtitle {{ color: var(--muted); margin: 0; }}
main {{ padding: 22px 24px 60px; }}
.banner {{ background: var(--warn-bg); color: var(--warn); border: 1px solid #f4cfb8; border-radius: 10px; padding: 12px 16px; margin: 18px 0; font-size: 0.95rem; }}
section {{ background: var(--panel); border: 1px solid var(--line); border-radius: 12px; padding: 20px; margin: 18px 0; }}
.kpis {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(170px, 1fr)); gap: 12px; margin: 18px 0; }}
.kpi {{ background: var(--panel); border: 1px solid var(--line); border-radius: 12px; padding: 16px; }}
.kpi-value {{ font-size: 1.8rem; font-weight: 700; color: var(--accent); }}
.kpi-label {{ color: var(--muted); font-size: 0.88rem; }}
.table-wrap {{ overflow-x: auto; margin: 10px 0 4px; }}
table {{ width: 100%; border-collapse: collapse; font-size: 0.9rem; }}
caption {{ text-align: left; font-weight: 600; margin: 4px 0 8px; color: var(--muted); }}
th, td {{ border-bottom: 1px solid var(--line); padding: 9px 10px; text-align: left; vertical-align: top; }}
th {{ background: #f0f3f9; font-weight: 600; white-space: nowrap; }}
td.num, th.num {{ text-align: right; font-variant-numeric: tabular-nums; white-space: nowrap; }}
code {{ font-family: ui-monospace, SFMono-Regular, Consolas, monospace; font-size: 0.84em; background: #eef2f8; padding: 1px 5px; border-radius: 4px; }}
.muted {{ color: var(--muted); font-size: 0.9rem; }}
.badge {{ display: inline-block; padding: 2px 9px; border-radius: 999px; font-size: 0.8rem; font-weight: 600; }}
.badge-unavailable {{ background: var(--warn-bg); color: var(--warn); }}
.badge-ok {{ background: var(--ok-bg); color: var(--ok); }}
.chart-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(330px, 1fr)); gap: 14px; }}
.chart-card {{ border: 1px solid var(--line); border-radius: 10px; padding: 14px; }}
.bar-row {{ display: grid; grid-template-columns: 185px 1fr 92px; align-items: center; gap: 8px; margin: 8px 0; font-size: 0.84rem; }}
.bar-label {{ color: var(--muted); }}
.bar-track {{ background: #e9eef6; border-radius: 999px; height: 11px; overflow: hidden; }}
.bar-fill {{ background: var(--accent); height: 100%; border-radius: 999px; }}
.bar-value {{ text-align: right; font-variant-numeric: tabular-nums; white-space: nowrap; }}
details {{ border-top: 1px solid var(--line); margin-top: 12px; padding-top: 10px; }}
summary {{ cursor: pointer; font-weight: 600; }}
.links a {{ color: var(--accent); }}
footer {{ color: var(--muted); font-size: 0.85rem; text-align: center; margin-top: 24px; }}
@media (max-width: 640px) {{ .bar-row {{ grid-template-columns: 1fr; gap: 2px; }} .bar-value {{ text-align: left; }} }}
</style>
</head>
<body>
<header>
  <div class="inner">
    <h1>Türkçe Çağrı Transkriptlerinde Empati Ölçümü</h1>
    <p class="subtitle">EAS-T v0.1.0 · sentetik kontrollü çift karşılaştırması · <code>valid_for_inference: false</code></p>
  </div>
</header>
<main>
  <div class="banner">
    <strong>Yöntemsel uyarı:</strong> Tüm etiketler sentetiktir; EAS-T, özgün EDÖ'nün
    (Malakcıoğlu, 2022) 13 maddelik öz-bildirim yapısından türetilmiş, psikometrik olarak
    doğrulanmamış bir transkript uyarlamasıdır. Bu pano gerçek çağrı performansı, insan
    hakem değerlendirmesi veya genellenebilir model sıralaması iddiası taşımaz.
  </div>

  <div class="kpis">{kpi_html}</div>

  <section id="ozet">
    <h2>Kapsam ve çalıştırma özeti</h2>
    <p>Bu deney yalnızca <strong>empati</strong> ölçümüne odaklanır. Uyum, kimlik doğrulama,
    yanlış politika veya süreç doğruluğu gibi boyutlar kapsam dışıdır. Değerlendirme,
    12 senaryo × 5 empati kusuru = 60 dengeli çift (120 çağrı) üzerinde yapılır.</p>
    <p>Çalıştırılan modeller:</p>
    <ul>{executed_html}</ul>
    {unavailable_html}
    <p class="muted">Üretim zamanı (UTC): {esc(summary["generated_at"])}</p>
  </section>

  {render_status_tables(summary, status, config)}
  {render_model_table(summary)}
  {render_defect_chart(summary)}
  {render_subscales(summary)}

  <section id="yontem" class="links">
    <h2>Yöntem, sınırlılıklar ve belgeler</h2>
    <ul>
      <li><a href="{REPO_URL}/blob/main/docs/makale.md">Makale (Türkçe)</a></li>
      <li><a href="{REPO_URL}/blob/main/docs/veri_karti.md">Veri kartı</a></li>
      <li><a href="{REPO_URL}/blob/main/rubrics/eas_2022.json">Özgün EDÖ 2022 maddeleri (JSON)</a></li>
      <li><a href="{REPO_URL}/blob/main/rubrics/eas_t_transcript_v1.json">EAS-T transkript rubriği (JSON)</a></li>
      <li><a href="{REPO_URL}/blob/main/docs/results/ozet_v0.1.0.json">Özet JSON (<code>valid_for_inference: false</code>)</a></li>
      <li><a href="{REPO_URL}/blob/main/docs/results/satir_duzeyi_v0.1.0.jsonl">Satır düzeyi sonuçlar (JSONL)</a></li>
      <li><a href="{REPO_URL}">Depo ana sayfası</a></li>
    </ul>
    <p class="muted">EAS-T puanı: 13 maddenin toplamı (13–65), ters madde yok; raporlama için
    0–100 dönüşümü: <code>((toplam - 13) / 52) × 100</code>. Alt ölçekler: SI (1, 4, 10, 12),
    CB (2, 5, 6, 8, 11), EI (3, 7, 9, 13).</p>
  </section>
</main>
<footer>tr-empathy-bench · v0.1.0 · sentetik değerlendirme çalışması</footer>
</body>
</html>
"""


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--summary",
        type=Path,
        default=ROOT / "docs" / "results" / "ozet_v0.1.0.json",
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
        "--out",
        type=Path,
        default=ROOT / "docs" / "index.html",
    )
    args = parser.parse_args()

    summary = json.loads(args.summary.read_text(encoding="utf-8"))
    status = json.loads(args.status.read_text(encoding="utf-8"))
    config = json.loads(args.config.read_text(encoding="utf-8"))
    html_text = render_dashboard(summary, status, config)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(html_text, encoding="utf-8", newline="\n")
    print(f"Pano yazıldı: {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
