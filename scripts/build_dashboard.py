# ruff: noqa: E501
"""Özet JSON'lardan Türkçe, çevrimdışı çalışan statik HTML panosu üretir.

Pano ana akışta güncel yarı-sentetik/gerçekçi v2 çalışmasını gösterir; tamamen
sentetik v1 pilot çalışması sayfanın en altındaki arşiv bölümünde korunur.
"""

from __future__ import annotations

import argparse
import html
import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
REPO_URL = "https://github.com/alikula37/tr-empathy-bench"
SITE_URL = "https://alikula37.github.io/tr-empathy-bench/"

DEFAULT_DEFECT_NAMES = {
    "missing_empathy": "Empati ifadelerinin kaldırılması",
    "dismissive_tone": "Küçümseyen / duyarsız ton",
    "empty_reassurance": "İçi boş teselli / abartılı vaat",
    "premature_close": "Erken kapatma",
    "overtalk": "Aşırı konuşma / müşteriyi dinlememe",
}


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
    summary: dict[str, Any],
    status: dict[str, Any],
    config: dict[str, Any],
    *,
    prefix: str = "",
    version_label: str = "",
) -> str:
    labels = {model["key"]: model for model in config["models"]}
    model_status = status.get("models", {})
    requested_rows = []
    for key in config["requested"]:
        meta = labels[key]
        entry = model_status.get(key, {})
        status_value = entry.get("status", "çalıştırılmadı")
        badge = "badge-ok" if status_value == "completed" else "badge-soft"
        requested_rows.append(
            "<tr>"
            f"<td><code>{esc(key)}</code></td>"
            f"<td>{esc(meta['label'])}</td>"
            f"<td>{esc(meta['role'])}</td>"
            f"<td><span class='badge {badge}'>{esc(status_value)}</span></td>"
            f"<td class='num'>{entry.get('completed_tasks', 0)}/{entry.get('total_tasks', 0)}</td>"
            f"<td>{esc(entry.get('note_tr') or '-')}</td>"
            "</tr>"
        )
    fallback_rows = []
    for key in config.get("fallbacks", []):
        meta = labels[key]
        entry = model_status.get(key)
        status_value = entry.get("status", "çalıştırılmadı") if entry else "çalıştırılmadı"
        badge = "badge-ok" if status_value == "completed" else "badge-soft"
        completed = (
            f"{entry.get('completed_tasks', 0)}/{entry.get('total_tasks', 0)}" if entry else "—"
        )
        fallback_rows.append(
            "<tr>"
            f"<td><code>{esc(key)}</code></td>"
            f"<td>{esc(meta['label'])}</td>"
            f"<td>{esc(entry.get('role', meta['role']) if entry else meta['role'])}</td>"
            f"<td><span class='badge {badge}'>{esc(status_value)}</span></td>"
            f"<td class='num'>{completed}</td>"
            f"<td>{esc(meta.get('fallback_for') or '-')}</td>"
            "</tr>"
        )
    if summary.get("unavailable_requested_models"):
        intro = (
            "İlk çalışmada istenen dört model sağlayıcı kota sınırına takıldı; "
            "durumları aşağıdaki tabloda açıkça işaretlendi. Sonuçlar yalnızca "
            "erişilebilen iki yedek model için raporlanır."
        )
    else:
        intro = (
            "Bu çalışmada istenen modellerin tamamı çalıştırıldı ve tamamlandı; "
            "yedek modeller çağrılmadı. Tamamlanan görev sayıları çalıştırma durum kaydından gelir."
        )
    return f"""
    <section id="{esc(prefix)}erisim">
      <details>
        <summary>{esc(version_label)}Model erişim ve çalıştırma kaydı (teknik)</summary>
        <p class="muted">{intro}</p>
        <div class="table-wrap">
        <table>
          <caption>{esc(version_label)}İstenen modeller</caption>
          <thead><tr><th>Anahtar</th><th>Model</th><th>Rol</th><th>Durum</th><th>Tamamlanan</th><th>Not</th></tr></thead>
          <tbody>{"".join(requested_rows)}</tbody>
        </table>
        </div>
        <div class="table-wrap">
        <table>
          <caption>{esc(version_label)}Yedek modeller</caption>
          <thead><tr><th>Anahtar</th><th>Model</th><th>Rol</th><th>Durum</th><th>Tamamlanan</th><th>Yerine</th></tr></thead>
          <tbody>{"".join(fallback_rows)}</tbody>
        </table>
        </div>
      </details>
    </section>
    """


def render_model_table(
    summary: dict[str, Any],
    *,
    prefix: str = "",
    heading: str = "Model karşılaştırması",
    extra_note: str = "",
) -> str:
    role_labels = {"decision": "karar", "chat": "sohbet"}
    rows = []
    identity_rows = []
    for model in summary["by_model"].values():
        rows.append(
            "<tr>"
            f"<td data-label='Model'><strong>{esc(model['label'])}</strong></td>"
            f"<td data-label='Rol'>{esc(role_labels.get(model.get('role', ''), model.get('role', '-')))}</td>"
            f"<td data-label='Temiz ort.' class='num'>{num(model['mean_clean_total'])}</td>"
            f"<td data-label='Kusurlu ort.' class='num'>{num(model['mean_defect_total'])}</td>"
            f"<td data-label='Ort. fark' class='num'><strong>{num(model['mean_delta_total'])}</strong></td>"
            f"<td data-label='Temiz sürüme daha yüksek puan' class='num'>{model['detected']}/{model['n_pairs']} · <strong>{pct(model['detection_rate'])}</strong>"
            f"<br><span class='muted'>{ci_text(model.get('wilson_95'))}</span></td>"
            f"<td data-label='Normalize fark (0-100) / GA' class='num'>{num(model['mean_delta_normalized_100'])}"
            f"<br><span class='muted'>{ci_text(model.get('delta_total_bootstrap_95'), num)}</span></td>"
            "</tr>"
        )
        identity_rows.append(
            f"<li><strong>{esc(model['label'])}</strong>: "
            f"<code>{esc(model.get('provider_id', ''))}/{esc(model.get('model_id', ''))}</code></li>"
        )
    note = (
        " Her model için 120 değerlendirme vardır. Parantez içi değerler tahmini hata payını "
        "gösterir: oranlarda Wilson %95 güven aralığı, ortalama farkta 2000 tekrarlı bootstrap "
        "%95 güven aralığı."
    )
    if extra_note:
        note = f"{note} {extra_note}"
    return f"""
    <section id="{esc(prefix)}karsilastirma">
      <h2>{esc(heading)}</h2>
      <p class="muted">Puan ayrımı kuralı: aynı çiftte temiz görüşmenin EAS-T toplam puanı,
      empati kusuru eklenmiş görüşmenin toplamından büyükse model temiz sürüme daha
      yüksek puan vermiş sayılır (fark &gt; 0).{esc(note)}</p>
      <div class="table-wrap">
      <table class="compact-table">
        <thead><tr>
          <th>Model</th><th>Rol</th><th>Temiz ort.</th><th>Kusurlu ort.</th><th>Ort. fark</th>
          <th>Temiz sürüme daha yüksek puan</th><th>Normalize fark (0-100) / GA</th>
        </tr></thead>
        <tbody>{"".join(rows)}</tbody>
      </table>
      </div>
      <details class="model-ids">
        <summary>Model kimlikleri ve sağlayıcı bilgileri</summary>
        <ul>{"".join(identity_rows)}</ul>
      </details>
    </section>
    """


def _defect_names(summary: dict[str, Any], use_dataset_labels: bool) -> dict[str, str]:
    if use_dataset_labels:
        labels = summary.get("dataset", {}).get("defect_labels_tr")
        if labels:
            return labels
    return DEFAULT_DEFECT_NAMES


def render_defect_chart(
    summary: dict[str, Any],
    *,
    defect_names: dict[str, str] | None = None,
    prefix: str = "",
    heading: str = "Kusur türüne göre ayrım",
) -> str:
    names = defect_names or DEFAULT_DEFECT_NAMES
    blocks = []
    for model in summary["by_model"].values():
        bars = []
        for defect, name_tr in names.items():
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
    <section id="{esc(prefix)}kusurlar">
      <h2>{esc(heading)}</h2>
      <p class="muted">Her çubuk, o empati kusuru türünde temiz sürüme kusurlu sürümden
      daha yüksek puan verilen çift oranını gösterir.</p>
      <div class="chart-grid">{"".join(blocks)}</div>
    </section>
    """


def render_defect_table(
    summary: dict[str, Any],
    defect_names: dict[str, str],
    *,
    prefix: str = "",
    heading: str = "Kusur türüne göre puan kırılımı",
) -> str:
    rows = []
    for model in summary["by_model"].values():
        for defect, name_tr in defect_names.items():
            item = model["by_defect"].get(defect)
            if not item:
                continue
            rows.append(
                "<tr>"
                f"<td>{esc(model['label'])}</td>"
                f"<td>{esc(name_tr)}</td>"
                f"<td class='num'>{item['detected']}/{item['n_pairs']}</td>"
                f"<td class='num'><strong>{pct(item['detection_rate'])}</strong></td>"
                f"<td class='num'>{num(item['mean_clean_total'])}</td>"
                f"<td class='num'>{num(item['mean_defect_total'])}</td>"
                f"<td class='num'>{num(item['mean_delta_total'])}</td>"
                "</tr>"
            )
    return f"""
    <section id="{esc(prefix)}kusur-tablosu">
      <h2>{esc(heading)}</h2>
      <div class="table-wrap">
      <table>
        <thead><tr><th>Model</th><th>Kusur türü</th><th>Temiz sürüme yüksek / çift</th><th>Ayrım oranı</th>
        <th>Temiz ort. (13-65)</th><th>Kusurlu ort. (13-65)</th><th>Ort. fark</th></tr></thead>
        <tbody>{"".join(rows)}</tbody>
      </table>
      </div>
    </section>
    """


def render_subscales(
    summary: dict[str, Any],
    *,
    prefix: str = "",
    heading: str = "Alt ölçek ve madde düzeyi",
) -> str:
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
    <section id="{esc(prefix)}alt-olcekler">
      <h2>{esc(heading)}</h2>
      <div class="table-wrap">
      <table>
        <thead><tr><th>Model</th><th>Alt ölçek</th><th>Temiz ort.</th><th>Kusurlu ort.</th><th>Ort. fark</th></tr></thead>
        <tbody>{rows_html}</tbody>
      </table>
      </div>
      {"".join(item_blocks)}
    </section>
    """


def render_kpis(summary: dict[str, Any]) -> str:
    meta = summary.get("dataset", {})
    kpis = [
        ("Çift", str(summary["n_pairs"])),
        ("Çağrı / model", str(meta.get("n_calls", "-"))),
        ("Değerlendirme satırı", str(summary["n_rows"])),
        ("Çalıştırılan model", str(summary["n_models"])),
        ("İstenen model", str(len(summary.get("requested_models", [])))),
        ("İnsan doğrulama", "Yok"),
    ]
    return (
        "<div class='kpis'>"
        + "".join(
            f"<div class='kpi'><div class='kpi-value'>{esc(value)}</div><div class='kpi-label'>{esc(label)}</div></div>"
            for label, value in kpis
        )
        + "</div>"
    )


def _v1_caveat(summary: dict[str, Any]) -> str:
    base = (
        "Tüm sonuçlar sentetik, kontrollü kusurlu Türkçe çağrı çiftlerine dayanır. "
        "İnsan hakem doğrulaması yoktur; gerçek çağrı performansı, psikometrik geçerlik "
        "veya genellenebilirlik iddiası taşımaz."
    )
    unavailable = summary.get("unavailable_requested_models", [])
    executed_labels = [model["label"] for model in summary.get("by_model", {}).values()]
    if unavailable and not executed_labels:
        return base
    if unavailable and len(unavailable) == len(summary.get("requested_models", [])):
        return (
            "İlk çalışmada istenen dört model sağlayıcı kota sınırına takıldı; "
            f"sonuçlar iki erişilebilir yedek modelden ({', '.join(executed_labels)}) gelir. "
            "Tüm sonuçlar sentetik, kontrollü kusurlu Türkçe çağrı çiftlerine dayanır; "
            "insan hakem doğrulaması yoktur ve gerçek çağrı performansı iddiası taşımaz."
        )
    return summary.get("caveat_tr", base)


def render_version_intro(
    summary: dict[str, Any],
    *,
    version: str,
    heading: str,
    description: str,
    extra_html: str = "",
) -> str:
    executed_html = "".join(
        f"<li>{esc(model['label'])} (<code>{esc(model.get('provider_id', ''))}/{esc(model.get('model_id', ''))}</code>)</li>"
        for model in summary["by_model"].values()
    )
    unavailable_html = ""
    if summary.get("unavailable_requested_models"):
        unavailable_html = (
            "<p class='muted'>Kota sınırına takılan istenen modeller: "
            + ", ".join(
                f"{esc(item['label'])} ({esc(item['status'])})"
                for item in summary["unavailable_requested_models"]
            )
            + ".</p>"
        )
    if version == "v0.1.0":
        caveat = _v1_caveat(summary)
    else:
        caveat = ""
    caveat_html = f"<p class='muted'>{esc(caveat)}</p>" if caveat else ""
    rubric_version = summary.get("rubric", {}).get("version", "")
    if version == "v0.1.0":
        if rubric_version:
            chips = f"<p class='version-meta'><span class='chip'>{esc(version)}</span> <span class='chip chip-soft'>{esc(rubric_version)}</span></p>"
        else:
            chips = f"<p class='version-meta'><span class='chip'>{esc(version)}</span></p>"
        section_id = version
    else:
        chips = ""
        section_id = "guncel-calisma"
    return f"""
    <section id="{esc(section_id)}" class="version-intro">
      {chips}
      <h2>{esc(heading)}</h2>
      <p>{esc(description)}</p>
      {extra_html}
      {render_kpis(summary)}
      <p>Çalıştırılan modeller:</p>
      <ul>{executed_html}</ul>
      {unavailable_html}
      {caveat_html}
      <p class="muted">Özet üretim zamanı (UTC): {esc(summary.get("generated_at", "-"))}</p>
    </section>
    """


def render_current_overview(summary: dict[str, Any]) -> str:
    if summary.get("unavailable_requested_models"):
        models_status = (
            f"{summary['n_models']} model; "
            f"{len(summary['unavailable_requested_models'])} istenen model kota sınırına takıldı"
        )
    else:
        models_status = (
            f"{summary['n_models']} istenen model (tamamı tamamlandı; yedek çalıştırılmadı)"
        )
    row = (
        "<tr>"
        "<td><strong>Güncel çalışma · yarı-sentetik/gerçekçi veri (Aralık 2026)</strong></td>"
        "<td>Yarı-sentetik/gerçekçi (12 kurgusal vaka tohumu × 5 empati kusuru)</td>"
        "<td>EAS-T deneysel puanlama cetveli</td>"
        f"<td class='num'>{esc(summary['n_pairs'])}</td>"
        f"<td class='num'>{esc(summary['n_rows'])}</td>"
        f"<td>{esc(models_status)}</td>"
        f"<td>{esc('Yok')}</td>"
        "</tr>"
    )
    return f"""
    <section id="ozet">
      <h2>Güncel çalışma özeti</h2>
      <p class="muted">Bu sayfa, Aralık 2026'da tamamlanan yarı-sentetik/gerçekçi çalışmanın
      sonuçlarını gösterir. Veri, gerçek müşteri şikâyetlerinde sık görülen konulardan
      soyutlanarak bu proje için yazılmış 12 kurgusal senaryo ve kural gereği eklenmiş
      konuşma gürültüsüyle üretilmiştir; içinde gerçek çağrı, müşteri veya şirket verisi
      yoktur. Tüm sonuçlar yalnızca bu kurgusal veri kümesini betimler; bağımsız insan
      uzman doğrulaması yoktur.</p>
      <div class="table-wrap">
      <table>
        <thead><tr><th>Çalışma</th><th>Veri kümesi</th><th>Rubrik</th><th>Çift</th><th>Satır</th>
        <th>Çalıştırılan model</th><th>İnsan doğrulama</th></tr></thead>
        <tbody>{row}</tbody>
      </table>
      </div>
    </section>
    """


def _hero_stats(summary: dict[str, Any]) -> list[tuple[str, str, str]]:
    by_model = list(summary.get("by_model", {}).values())
    n_models = len(by_model)
    n_pairs = summary.get("n_pairs", 0)
    n_rows = summary.get("n_rows", 0)
    defect_names = _defect_names(summary, use_dataset_labels=True)
    defect_keys = list(by_model[0].get("by_defect", {})) if by_model else list(defect_names)
    n_defects = len(defect_keys)
    full_defects = sum(
        1
        for defect in defect_keys
        if by_model
        and all(
            model.get("by_defect", {}).get(defect, {}).get("detected")
            == model.get("by_defect", {}).get(defect, {}).get("n_pairs", -1)
            for model in by_model
        )
    )
    per_defect = 0
    if by_model and defect_keys:
        per_defect = by_model[0].get("by_defect", {}).get(defect_keys[0], {}).get("n_pairs", 0)
    total_pairs = sum(model.get("n_pairs", 0) for model in by_model)
    total_positive = sum(model.get("detected", 0) for model in by_model)
    positive_pct = 100.0 * total_positive / total_pairs if total_pairs else 0.0
    rows_per_model = n_rows // n_models if n_models else 0
    defect_note = f"her türde {per_defect}/{per_defect} çift" if full_defects == n_defects else ""
    return [
        (
            f"{n_models} dil modeli",
            "aynı görüşmeleri puanladı",
            f"her biri {rows_per_model} değerlendirme satırı",
        ),
        (
            f"{n_pairs} çift",
            "eşleştirilmiş görüşme",
            f"{n_pairs} temiz + {n_pairs} empati kusurlu döküm",
        ),
        (
            f"{n_defects} kusur türü",
            "kurgusal olarak eklendi",
            defect_note or "temiz–kusurlu karşılaştırma",
        ),
        (
            f"%{positive_pct:.0f}",
            "temiz sürüme daha yüksek puan",
            f"{total_positive}/{total_pairs} karşılaştırma; başarı oranı değil",
        ),
    ]


def render_hero(summary: dict[str, Any]) -> str:
    cards = "".join(
        "<div class='highlight'>"
        f"<div class='highlight-value'>{esc(value)}</div>"
        f"<div class='highlight-label'>{esc(label)}</div>"
        f"<div class='highlight-sub'>{esc(sub)}</div>"
        "</div>"
        for value, label, sub in _hero_stats(summary)
    )
    return f"""
    <section id="giris" class="hero" aria-label="Giriş">
      <p class="hero-kicker">Açık kaynak araştırma · Türkçe müşteri görüşmeleri</p>
      <h1>Yapay zekâ empati puanı verdiğinde gerçekten neyi ölçer?</h1>
      <p class="hero-lead">Çağrı merkezlerinde empati çoğu zaman tek bir kalite puanının
      içinde kaybolur; bu çalışma yalnızca empatiye odaklanan deneysel bir puanlama cetveli
      geliştirir. 12 kurgusal şikâyet senaryosunun temiz ve empati kusuru eklenmiş
      sürümlerini dört dil modeline puanlattık. Bu sayfada ne ölçtüğümüzü, dört modelin
      puanlarını ve sonuçların neden gerçek performans sayılamayacağını
      bulacaksınız.</p>
      <p class="hero-tag">İçerikte gerçek çağrı, müşteri veya şirket verisi yoktur.</p>
      <div class="highlights">{cards}</div>
      <p class="hero-note"><strong>Nasıl okunmalı?</strong> Bu sayılar bir doğruluk ya da
      başarı oranı değildir. Kusurlar kural gereği eklendi; sonuçlar yalnızca bu kurgusal
      veri kümesini betimler ve bağımsız insan uzmanlarca doğrulanmamıştır.</p>
    </section>
    """


def render_dashboard(
    summary: dict[str, Any],
    status: dict[str, Any],
    config: dict[str, Any],
    v2: dict[str, Any] | None = None,
) -> str:
    v1_sections = "".join(
        [
            render_version_intro(
                summary,
                version="v0.1.0",
                heading="İlk pilot çalışma · tamamen sentetik",
                description=(
                    "Bu arşiv kaydı, tamamen sentetik ilk pilot çalışmaya aittir. Yalnızca "
                    "empati ölçülür; uyum, kimlik doğrulama, yanlış politika veya süreç "
                    "doğruluğu gibi boyutlar kapsam dışıdır. Değerlendirme, 12 senaryo × 5 "
                    "empati kusuru = 60 dengeli çift (120 çağrı) üzerinde yapılmıştır."
                ),
                extra_html=(
                    "<p class='muted'>İlk çalışmada istenen dört model sağlayıcı kota sınırına "
                    "takıldı; sonuçlar iki erişilebilir yedek modelden gelir.</p>"
                ),
            ),
            render_status_tables(
                summary, status, config, prefix="arsiv-", version_label="v0.1.0 · "
            ),
            render_model_table(summary, prefix="arsiv-", heading="Model karşılaştırması (v0.1.0)"),
            render_defect_chart(
                summary,
                prefix="arsiv-",
                heading="Kusur türüne göre ayrım (v0.1.0)",
            ),
            render_subscales(
                summary, prefix="arsiv-", heading="Alt ölçek ve madde düzeyi (v0.1.0)"
            ),
        ]
    )

    archive = f"""
  <section id="arsiv" class="archive">
    <h2>Arşiv: ilk pilot çalışma</h2>
    <p class="muted">Bu bölüm, tamamen sentetik ilk pilot çalışmanın (v0.1.0, Aralık 2026)
    tarihsel kaydıdır. Güncel değerlendirme yalnızca yukarıdaki yarı-sentetik/gerçekçi
    ikinci çalışmaya dayanır; ilk pilot sonuçları ana anlatıya dahil değildir.</p>
    <details>
      <summary>İlk pilot çalışmanın (v0.1.0) sonuçlarını göster</summary>
      {v1_sections}
      <ul class="links">
        <li><a href="{REPO_URL}/blob/main/docs/results/ozet_v0.1.0.json">v0.1.0 özet JSON</a></li>
        <li><a href="{REPO_URL}/blob/main/docs/results/satir_duzeyi_v0.1.0.jsonl">v0.1.0 satır düzeyi sonuçlar (JSONL)</a></li>
        <li><a href="{REPO_URL}/blob/main/rubrics/eas_t_transcript_v1.json">EAS-T transkript rubriği v1 (JSON)</a></li>
      </ul>
    </details>
  </section>
    """

    if v2 is not None:
        v2_summary = v2["summary"]
        v2_status = v2["status"]
        v2_config = v2["config"]
        defect_names = _defect_names(v2_summary, use_dataset_labels=True)
        hero = render_hero(v2_summary)
        overview = render_current_overview(v2_summary)
        main_sections = "".join(
            [
                render_version_intro(
                    v2_summary,
                    version="v0.2.0",
                    heading="Güncel çalışma · yarı-sentetik/gerçekçi veri (Aralık 2026)",
                    description=(
                        "Güncel çalışma, gerçek müşteri şikâyetlerinde sık görülen konulardan "
                        "soyutlanarak bu proje için yazılmış 12 kurgusal senaryo ve kural "
                        "gereği eklenmiş konuşma gürültüsüyle üretilmiş yarı-sentetik/gerçekçi "
                        "bir derlem kullanır. 12 senaryo × 5 empati kusuru = 60 dengeli çift "
                        "(120 görüşme dökümü) incelenir. İçerikte gerçek çağrı, müşteri veya "
                        "şirket verisi yoktur."
                    ),
                    extra_html=(
                        "<p class='muted'>Karar modelleri her puana olasılık verir, sohbet "
                        "modelleri doğrudan tam sayı puan yazar; bu yüzden iki türün puanları "
                        "birebir aynı ölçekte değildir. Dört modelin tamamı 120/120 görevi "
                        "tamamlamıştır; yedek model çalıştırılmamıştır. Sonuçlar yalnızca bu "
                        "kurgusal veri kümesini betimler; bağımsız insan uzman doğrulaması yoktur.</p>"
                    ),
                ),
                render_status_tables(
                    v2_summary,
                    v2_status,
                    v2_config,
                    prefix="v2-",
                ),
                render_model_table(
                    v2_summary,
                    prefix="v2-",
                    heading="Model karşılaştırması",
                    extra_note=(
                        "Güncel çalışmada istenen dört modelin tamamı 120/120 görev "
                        "tamamlamıştır; yedek modeller çağrılmamıştır."
                    ),
                ),
                render_defect_chart(
                    v2_summary,
                    defect_names=defect_names,
                    prefix="v2-",
                    heading="Kusur türüne göre ayrım",
                ),
                render_defect_table(
                    v2_summary,
                    defect_names,
                    prefix="v2-",
                    heading="Kusur türüne göre puan kırılımı",
                ),
                render_subscales(
                    v2_summary,
                    prefix="v2-",
                    heading="Alt ölçek ve madde düzeyi",
                ),
            ]
        )
        links_v2 = f"""
        <li><a href="{REPO_URL}/blob/main/docs/veri_karti.md">Veri kartı</a></li>
        <li><a href="{REPO_URL}/blob/main/docs/insan_hakem_protokolu.md">İnsan uzman değerlendirme protokolü</a></li>
        <li><a href="{REPO_URL}/blob/main/rubrics/eas_t_transcript_v2.json">EAS-T deneysel puanlama cetveli (JSON)</a></li>
        <li><a href="{REPO_URL}/blob/main/docs/results/ozet_v0.2.0.json">Özet sonuçlar (JSON)</a></li>
        <li><a href="{REPO_URL}/blob/main/docs/results/satir_duzeyi_v0.2.0.jsonl">Satır düzeyi sonuçlar (JSONL)</a></li>
        <li><a href="{REPO_URL}/blob/main/docs/results/cift_analizi_v0.2.0.jsonl">Çift analizi (JSONL)</a></li>
        <li><a href="{REPO_URL}/blob/main/docs/results/model_durumu_v0.2.0.json">Model durumu (JSON)</a></li>
        <li><a href="{REPO_URL}/blob/main/docs/sonuclar/otomatik_ozet_v0.2.0.md">Otomatik sonuç özeti (Markdown)</a></li>"""
    else:
        hero = render_hero(summary)
        overview = ""
        main_sections = ""
        links_v2 = ""

    nav_html = (
        "<nav class='nav' aria-label='Bölümler'>"
        "<a href='#giris'>Giriş</a>"
        + ("<a href='#ozet'>Özet</a>" if overview else "")
        + ("<a href='#v2-karsilastirma'>Sonuçlar</a>" if v2 is not None else "")
        + ("<a href='#v2-kusurlar'>Kusur türleri</a>" if v2 is not None else "")
        + ("<a href='#v2-alt-olcekler'>Alt ölçekler</a>" if v2 is not None else "")
        + "<a href='#yontem'>Veri ve yöntem</a>"
        + ("<a href='#guncel-calisma'>Çalışma kaydı</a>" if v2 is not None else "")
        + "<a href='#arsiv'>Arşiv</a>"
        "</nav>"
    )

    return f"""<!doctype html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Yapay zekâ empati puanı verdiğinde neyi ölçer? · tr-empathy-bench</title>
<meta name="description" content="Türkçe müşteri görüşmelerinde yalnızca empatiyi ölçen açık kaynak, deneysel bir çalışma: dört dil modeli, 60 kurgusal temiz-kusurlu çift ve sonuçların sınırları. Gerçek çağrı verisi içermez.">
<meta property="og:type" content="website">
<meta property="og:locale" content="tr_TR">
<meta property="og:title" content="Yapay zekâ empati puanı verdiğinde neyi ölçer? · tr-empathy-bench">
<meta property="og:description" content="Türkçe müşteri görüşmelerinde empatiyi ölçmeye odaklanan açık kaynak çalışma: dört dil modeli, 60 kurgusal temiz-kusurlu çift ve sonuçların sınırları.">
<meta property="og:url" content="{SITE_URL}">
<meta name="twitter:card" content="summary">
<style>
:root {{
  --bg: #f3f5f9; --panel: #ffffff; --ink: #141c2b; --muted: #5b677a;
  --line: #dfe5ee; --line-soft: #edf1f6; --accent: #23509d; --accent-dark: #173a76;
  --accent-soft: #e9f1fd; --teal: #0f6b62; --teal-soft: #e2f3f0;
  --ok: #176b45; --ok-bg: #e3f4ea; --warn: #8a3b12; --warn-bg: #fdf0e6;
  --shadow: 0 1px 2px rgba(20, 28, 43, 0.05), 0 8px 24px rgba(20, 28, 43, 0.04);
}}
* {{ box-sizing: border-box; }}
html {{ scroll-behavior: smooth; }}
body {{ margin: 0; font-family: "Segoe UI", system-ui, -apple-system, sans-serif; background: var(--bg); color: var(--ink); line-height: 1.6; }}
header {{ background: #ffffff; border-bottom: 1px solid var(--line); padding: 22px 24px 18px; }}
header .inner, main {{ max-width: 1180px; margin: 0 auto; }}
.eyebrow {{ margin: 0 0 6px; color: var(--teal); font-size: 0.78rem; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; }}
header .site-title {{ margin: 0; font-size: clamp(1.05rem, 1.7vw, 1.25rem); font-weight: 700; line-height: 1.3; letter-spacing: -0.01em; color: var(--muted); }}
h1 {{ margin: 0 0 8px; }}
h2 {{ margin: 0 0 10px; font-size: 1.32rem; letter-spacing: -0.01em; }}
h3 {{ margin: 0 0 12px; font-size: 1.02rem; }}
.nav {{ display: flex; flex-wrap: wrap; gap: 8px; margin-top: 14px; }}
.nav a {{ color: var(--accent-dark); background: var(--accent-soft); border: 1px solid #d3e0f6; border-radius: 999px; padding: 5px 13px; font-size: 0.85rem; font-weight: 600; text-decoration: none; transition: background 0.15s ease, color 0.15s ease; }}
.nav a:hover, .nav a:focus-visible {{ background: var(--accent); border-color: var(--accent); color: #ffffff; }}
main {{ padding: 24px 24px 60px; }}
section {{ background: var(--panel); border: 1px solid var(--line); border-radius: 14px; padding: 22px; margin: 18px 0; box-shadow: var(--shadow); scroll-margin-top: 16px; }}
.hero {{ background: linear-gradient(135deg, #173a76 0%, #23509d 55%, #0f6b62 100%); border: none; color: #ffffff; padding: 34px 30px 28px; }}
.hero-kicker {{ margin: 0 0 10px; color: #cfe0fb; font-size: 0.8rem; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; }}
.hero h1 {{ font-size: clamp(1.8rem, 4vw, 2.6rem); line-height: 1.14; letter-spacing: -0.02em; margin: 0 0 14px; max-width: 820px; }}
.hero-lead {{ margin: 0 0 12px; color: #eef4ff; font-size: 1.04rem; max-width: 860px; }}
.hero-tag {{ display: inline-block; margin: 2px 0 4px; padding: 5px 12px; border-radius: 999px; background: rgba(255, 255, 255, 0.14); border: 1px solid rgba(255, 255, 255, 0.24); color: #ffffff; font-size: 0.85rem; font-weight: 600; }}
.highlights {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(min(190px, 100%), 1fr)); gap: 12px; margin: 18px 0 10px; }}
.highlight {{ background: rgba(255, 255, 255, 0.12); border: 1px solid rgba(255, 255, 255, 0.2); border-radius: 12px; padding: 16px; }}
.highlight-value {{ font-size: 1.6rem; font-weight: 750; letter-spacing: -0.02em; line-height: 1.2; }}
.highlight-label {{ font-size: 0.9rem; font-weight: 650; margin-top: 4px; }}
.highlight-sub {{ font-size: 0.78rem; color: #d7e4fa; margin-top: 2px; }}
.hero-note {{ margin: 10px 0 0; color: #e6efff; font-size: 0.93rem; max-width: 900px; }}
.hero-note strong {{ color: #ffffff; }}
.banner {{ background: var(--warn-bg); color: var(--warn); border: 1px solid #f3d2bc; border-radius: 12px; padding: 12px 16px; margin: 0 0 18px; font-size: 0.93rem; }}
.version-intro {{ border-left: 4px solid var(--teal); }}
.version-meta {{ margin: 0 0 8px; }}
.chip {{ display: inline-block; background: var(--accent-soft); color: var(--accent-dark); border: 1px solid #d3e0f6; border-radius: 999px; padding: 1px 9px; font-size: 0.76rem; font-weight: 650; }}
.chip-soft {{ background: #eef2f8; color: var(--muted); border-color: var(--line); }}
.kpis {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(165px, 1fr)); gap: 12px; margin: 18px 0; }}
.kpi {{ background: var(--panel); border: 1px solid var(--line); border-radius: 12px; padding: 15px 16px; }}
.kpi-value {{ font-size: 1.75rem; font-weight: 750; color: var(--accent); letter-spacing: -0.02em; }}
.kpi-label {{ color: var(--muted); font-size: 0.86rem; }}
.table-wrap {{ overflow-x: auto; margin: 10px 0 4px; border: 1px solid var(--line-soft); border-radius: 10px; }}
table {{ width: 100%; border-collapse: collapse; font-size: 0.89rem; }}
caption {{ text-align: left; font-weight: 600; margin: 4px 0 8px; color: var(--muted); }}
th, td {{ border-bottom: 1px solid var(--line-soft); padding: 9px 11px; text-align: left; vertical-align: top; }}
tr:last-child td {{ border-bottom: none; }}
th {{ background: #f2f6fb; font-weight: 650; color: #2b3a50; white-space: normal; vertical-align: bottom; line-height: 1.35; }}
.compact-table {{ table-layout: fixed; width: 100%; font-size: 0.86rem; }}
.compact-table th, .compact-table td {{ padding: 8px 6px; overflow-wrap: normal; word-break: normal; }}
.compact-table th:nth-child(1) {{ width: 17%; }}
.compact-table th:nth-child(2) {{ width: 8%; }}
.compact-table th:nth-child(3) {{ width: 10%; }}
.compact-table th:nth-child(4) {{ width: 11%; }}
.compact-table th:nth-child(5) {{ width: 10%; }}
.compact-table th:nth-child(6) {{ width: 23%; }}
.compact-table th:nth-child(7) {{ width: 21%; }}
.model-ids {{ font-size: 0.86rem; }}
.model-ids li {{ margin: 3px 0; overflow-wrap: anywhere; }}
tbody tr:hover td {{ background: #f8fafd; }}
td.num, th.num {{ text-align: right; font-variant-numeric: tabular-nums; white-space: nowrap; }}
code {{ font-family: ui-monospace, SFMono-Regular, Consolas, monospace; font-size: 0.84em; background: #eef2f8; padding: 1px 5px; border-radius: 4px; }}
.muted {{ color: var(--muted); font-size: 0.9rem; }}
.badge {{ display: inline-block; padding: 2px 9px; border-radius: 999px; font-size: 0.79rem; font-weight: 650; }}
.badge-soft {{ background: var(--warn-bg); color: var(--warn); }}
.badge-ok {{ background: var(--ok-bg); color: var(--ok); }}
.chart-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(min(330px, 100%), 1fr)); gap: 14px; }}
.chart-card {{ border: 1px solid var(--line); border-radius: 12px; padding: 15px; background: #fcfdff; }}
.bar-row {{ display: grid; grid-template-columns: 185px 1fr 92px; align-items: center; gap: 8px; margin: 9px 0; font-size: 0.84rem; }}
.bar-label {{ color: var(--muted); }}
.bar-track {{ background: #e9eef6; border-radius: 999px; height: 10px; overflow: hidden; }}
.bar-fill {{ background: linear-gradient(90deg, var(--accent) 0%, #3d7bcc 100%); height: 100%; border-radius: 999px; }}
.bar-value {{ text-align: right; font-variant-numeric: tabular-nums; white-space: nowrap; }}
details {{ border-top: 1px solid var(--line); margin-top: 12px; padding-top: 10px; }}
summary {{ cursor: pointer; font-weight: 650; }}
.archive {{ background: #f8f9fc; border-style: dashed; box-shadow: none; }}
.archive summary {{ color: var(--accent-dark); }}
.links a {{ color: var(--accent); }}
.links li {{ margin: 3px 0; }}
footer {{ color: var(--muted); font-size: 0.84rem; text-align: center; margin-top: 26px; padding: 0 16px 32px; }}
@media (max-width: 640px) {{ .bar-row {{ grid-template-columns: 1fr; gap: 2px; }} .bar-value {{ text-align: left; }} header {{ padding: 18px 16px 14px; }} main {{ padding: 18px 16px 44px; }} section {{ padding: 17px; }} .hero {{ padding: 24px 20px 20px; }} }}
@media (max-width: 700px) {{
  .compact-table, .compact-table tbody, .compact-table tr, .compact-table td {{ display: block; width: 100%; }}
  .compact-table thead {{ display: none; }}
  .compact-table tr {{ border-bottom: 1px solid var(--line); padding: 9px 0; }}
  .compact-table tr:last-child {{ border-bottom: none; }}
  .compact-table td {{ border: none; padding: 3px 0; display: flex; justify-content: space-between; gap: 12px; text-align: right; }}
  .compact-table td::before {{ content: attr(data-label); flex: 1; text-align: left; color: var(--muted); font-weight: 600; }}
  .compact-table td:first-child {{ font-size: 1.02rem; padding-bottom: 5px; text-align: left; }}
  .compact-table td:first-child::before {{ content: ""; display: none; }}
}}
@media print {{ header {{ background: #ffffff; }} section {{ box-shadow: none; break-inside: avoid; }} .hero {{ background: #173a76; -webkit-print-color-adjust: exact; print-color-adjust: exact; }} }}
</style>
</head>
<body>
<header>
  <div class="inner">
    <p class="eyebrow">Açık kaynak araştırma · Türkçe müşteri görüşmeleri</p>
    <p class="site-title">Türkçe Çağrı Transkriptlerinde Empati Ölçümü</p>
    {nav_html}
  </div>
</header>
<main>
  {hero}
  <div class="banner">
    <strong>Kısa uyarı:</strong> Bu sonuçlar gerçek çağrı performansı veya insan hakem doğrulaması değildir; akademik çıkarım için doğrulanmamıştır.
  </div>

  {overview}
  {main_sections}

  <section id="yontem" class="links">
    <h2>Yöntem ve belgeler</h2>
    <ul>
      <li><a href="{REPO_URL}/blob/main/docs/makale.md">Makale (Türkçe)</a></li>
      <li><a href="{REPO_URL}/blob/main/docs/veri_karti.md">Veri kartı</a></li>
      <li><a href="{REPO_URL}/blob/main/rubrics/eas_2022.json">Özgün EDÖ 2022 maddeleri (JSON)</a></li>
      {links_v2}
      <li><a href="{REPO_URL}">Depo ana sayfası</a></li>
    </ul>
    <details>
      <summary>Veri, ölçüm ve teknik dosyalar hakkında ayrıntılar</summary>
    <p class="muted">Bu çalışma yalnızca empati kalitesine odaklanır; uyum, kimlik doğrulama,
    yanlış politika veya süreç doğruluğu kapsam dışıdır. EAS-T puanı, 13 maddenin toplamıdır
    (13–65) ve ters madde yoktur; raporlama için 0–100 dönüşümü:
    <code>((toplam - 13) / 52) × 100</code>. Alt ölçekler: SI (1, 4, 10, 12),
    CB (2, 5, 6, 8, 11), EI (3, 7, 9, 13).</p>
    </details>
  </section>

  <section id="teknik-ayrintilar">
    <details>
      <summary>Teknik ayrıntılar ve ön uyarılar</summary>
      <p>Bu panodaki güncel çıktılar <code>valid_for_inference: false</code> ve
      <code>human_validation: false</code> taşır. Sonuçlar tanımlayıcıdır; gerçek çağrı
      performansı, psikometrik geçerlik, insan hakem uzlaşması veya model sıralaması
      iddiası taşımaz.</p>
      <ul>
        <li>EAS-T, özgün EDÖ'nün (Malakcıoğlu, 2022) 13 maddelik öz-bildirim yapısından
        türetilmiş, psikometrik olarak doğrulanmamış bir transkript uyarlamasıdır.</li>
        <li>Özet şema alanları: <code>schema</code>, <code>dataset.version</code>,
        <code>rubric.version</code>, <code>synthetic</code>, <code>semi_synthetic</code>,
        <code>human_validation: false</code>, <code>valid_for_inference: false</code>,
        <code>caveat_tr</code>, <code>by_model</code>, <code>by_defect</code>,
        <code>wilson_95</code>, <code>delta_total_bootstrap_95</code>.</li>
        <li>Veri yarı-sentetiktir: gerçek müşteri şikâyeti senaryolarından soyutlanmış özgün
        vaka tohumları ve kural tabanlı ASR/diyalog gürültüsüyle üretilmiştir; gerçek çağrı,
        müşteri veya şirket verisi içermez.</li>
      </ul>
    </details>
  </section>

  {archive}
</main>
<footer>tr-empathy-bench · açık kaynak Türkçe empati ölçüm çalışması</footer>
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
        "--v2-summary",
        type=Path,
        default=ROOT / "docs" / "results" / "ozet_v0.2.0.json",
    )
    parser.add_argument(
        "--v2-status",
        type=Path,
        default=ROOT / "docs" / "results" / "model_durumu_v0.2.0.json",
    )
    parser.add_argument(
        "--v2-config",
        type=Path,
        default=ROOT / "configs" / "models_v2.json",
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
    v2 = None
    v2_paths = (args.v2_summary, args.v2_status, args.v2_config)
    if all(path.is_file() for path in v2_paths):
        v2 = {
            "summary": json.loads(args.v2_summary.read_text(encoding="utf-8")),
            "status": json.loads(args.v2_status.read_text(encoding="utf-8")),
            "config": json.loads(args.v2_config.read_text(encoding="utf-8")),
        }
    html_text = render_dashboard(summary, status, config, v2=v2)
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(html_text, encoding="utf-8", newline="\n")
    print(f"Pano yazıldı: {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
