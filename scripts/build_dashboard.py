# ruff: noqa: E501
"""Özet JSON'lardan Türkçe, çevrimdışı çalışan statik HTML panosu üretir.

Pano v0.1.0 (sentetik v1) sonuçlarını tek başına veya v0.2.0 (yarı-sentetik v2)
sonuçlarıyla birlikte iki sürüm olarak gösterebilir.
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
        badge = "badge-ok" if status_value == "completed" else "badge-unavailable"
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
        badge = "badge-ok" if status_value == "completed" else "badge-unavailable"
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
            "İstenen dört model birer deneme çağrısıyla sınandı. Kota/erişim engeli "
            "nedeniyle çalıştırılamayanlar aşağıda açıkça işaretlendi; sonuçlar yalnızca "
            "çalıştırılabilen yedek modeller için raporlanır."
        )
    else:
        intro = (
            "İstenen modellerin tamamı bu sürümde çalıştırılmış ve tamamlanmıştır; yedek "
            "modeller çağrılmamıştır. Tamamlanan görev sayıları çalıştırma durum kaydından gelir."
        )
    return f"""
    <section id="{esc(prefix)}erisim">
      <h2>{esc(version_label)}Model erişim durumu</h2>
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
    </section>
    """


def render_model_table(
    summary: dict[str, Any],
    *,
    prefix: str = "",
    heading: str = "Model karşılaştırması",
    extra_note: str = "",
) -> str:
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
    note = (
        " Parantez içi değerler Wilson %95 güven aralığı (algılama) ve 2000 tekrarlı "
        "bootstrap %95 güven aralığıdır (fark)."
    )
    if extra_note:
        note = f"{note} {extra_note}"
    return f"""
    <section id="{esc(prefix)}karsilastirma">
      <h2>{esc(heading)}</h2>
      <p class="muted">Algılama kuralı: aynı çiftte temiz çağrının EAS-T toplam puanı, kusurlu
      çağrının toplamından büyükse kusur algılanmış sayılır (fark &gt; 0).{esc(note)}</p>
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
    heading: str = "Kusur türüne göre algılama",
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
        <thead><tr><th>Model</th><th>Kusur türü</th><th>Algılanan / çift</th><th>Algılama oranı</th>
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
        "Tüm sonuçlar sentetik, kontrollü kusurlu Türkçe çağrı çiftlerine ve EAS-T "
        "transkript uyarlamasına dayanır. İnsan hakem doğrulaması yoktur; gerçek çağrı "
        "merkezi performansı, psikometrik geçerlik veya genellenebilirlik iddiası taşımaz."
    )
    unavailable = summary.get("unavailable_requested_models", [])
    executed_labels = [model["label"] for model in summary.get("by_model", {}).values()]
    if unavailable and not executed_labels:
        return base
    if unavailable and len(unavailable) == len(summary.get("requested_models", [])):
        return (
            f"{base} İstenen modellerin tamamı "
            f"({', '.join(item['label'] for item in unavailable)}) kota/erişim engeli "
            f"nedeniyle çalıştırılamamıştır; sonuçlar yalnızca erişilebilen yedek modeller "
            f"({', '.join(executed_labels)}) içindir."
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
            "<p class='muted'>Çalıştırılamayan istenen modeller: "
            + ", ".join(
                f"{esc(item['label'])} ({esc(item['status'])})"
                for item in summary["unavailable_requested_models"]
            )
            + ".</p>"
        )
    if version == "v0.1.0":
        # v0.1.0 özet JSON'u tarihsel kayıt olarak dondurulmuştur; panoda
        # güncel/gerçek erişim durumunu açıkça yansıtan caveat gösterilir.
        caveat = _v1_caveat(summary)
    else:
        caveat = summary.get("caveat_tr", "")
    caveat_html = f"<p class='muted'>{esc(caveat)}</p>" if caveat else ""
    return f"""
    <section id="{esc(version)}" class="version-intro">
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


def render_version_overview(summary: dict[str, Any], v2_summary: dict[str, Any]) -> str:
    v1_unavailable = len(summary.get("unavailable_requested_models", []))
    v2_status = (
        f"{v2_summary['n_models']} istenen model (tamamı tamamlandı; yedek çalıştırılmadı)"
        if not v2_summary.get("unavailable_requested_models")
        else f"{v2_summary['n_models']} model; {len(v2_summary['unavailable_requested_models'])} istenen çalıştırılamadı"
    )
    rows = [
        (
            "v0.1.0",
            "Sentetik v1 (12 senaryo × 5 kusur)",
            summary.get("rubric", {}).get("version", "EAS-T v1"),
            str(summary["n_pairs"]),
            str(summary["n_rows"]),
            f"{summary['n_models']} yedek model ({v1_unavailable} istenen model erişilemedi)",
            "Yok",
        ),
        (
            "v0.2.0",
            "Yarı-sentetik/gerçekçi v2 (12 özgün vaka tohumu × 5 gri alan kusuru)",
            v2_summary.get("rubric", {}).get("version", "EAS-T v2"),
            str(v2_summary["n_pairs"]),
            str(v2_summary["n_rows"]),
            v2_status,
            "Yok",
        ),
    ]
    body = "".join(
        "<tr>"
        f"<td><strong>{esc(version)}</strong></td>"
        f"<td>{esc(dataset)}</td>"
        f"<td><code>{esc(rubric)}</code></td>"
        f"<td class='num'>{esc(pairs)}</td>"
        f"<td class='num'>{esc(rows_n)}</td>"
        f"<td>{esc(models)}</td>"
        f"<td>{esc(human)}</td>"
        "</tr>"
        for version, dataset, rubric, pairs, rows_n, models, human in rows
    )
    return f"""
    <section id="surumler">
      <h2>Sürüm karşılaştırması</h2>
      <p class="muted">v0.1.0 verisi tamamen şablon tabanlı sentetiktir. v0.2.0 verisi ise
      gerçek müşteri şikayeti senaryolarından soyutlanarak oluşturulmuş özgün vaka tohumları
      ve kural tabanlı ASR/diyalog gürültüsü ile üretilmiş yarı-sentetik/gerçekçi bir derlemdir.
      Her iki sürümün tüm çıktıları <code>valid_for_inference: false</code> ve
      <code>human_validation: false</code> taşır; v1 sonuçları v2'ye taşınamaz.</p>
      <div class="table-wrap">
      <table>
        <thead><tr><th>Sürüm</th><th>Veri kümesi</th><th>Rubrik</th><th>Çift</th><th>Satır</th>
        <th>Çalıştırılan model</th><th>İnsan doğrulama</th></tr></thead>
        <tbody>{body}</tbody>
      </table>
      </div>
    </section>
    """


def render_highlights(summary: dict[str, Any]) -> str:
    by_model = list(summary.get("by_model", {}).values())
    if not by_model:
        return ""
    n_models = len(by_model)
    n_requested = len(summary.get("requested_models", [])) or n_models
    n_rows = summary.get("n_rows", 0)
    total_pairs = sum(model.get("n_pairs", 0) for model in by_model)
    total_detected = sum(model.get("detected", 0) for model in by_model)
    detection = f"%{100 * total_detected / total_pairs:.0f}" if total_pairs else "-"
    deltas = [m["mean_delta_total"] for m in by_model if m.get("mean_delta_total") is not None]
    delta_text = f"{min(deltas):.2f}–{max(deltas):.2f}".replace(".", ",") if deltas else "-"
    defect_keys = list(by_model[0].get("by_defect", {}))
    full_defects = sum(
        1
        for defect in defect_keys
        if all(
            model.get("by_defect", {}).get(defect, {}).get("detected")
            == model.get("by_defect", {}).get(defect, {}).get("n_pairs", -1)
            for model in by_model
        )
    )
    cards = [
        (
            f"{n_models}/{n_requested}",
            "İstenen model tamamlandı",
            f"{n_rows} değerlendirme satırı",
        ),
        (detection, "Kusur algılama oranı", f"{total_detected}/{total_pairs} çift"),
        (delta_text, "Ortalama puan farkı aralığı", "13–65 ölçeğinde modeller arası"),
        (
            f"{full_defects}/{len(defect_keys)}",
            "Kusur türünde tam algılama",
            "her türde 12/12 çift",
        ),
    ]
    body = "".join(
        "<div class='highlight'>"
        f"<div class='highlight-value'>{esc(value)}</div>"
        f"<div class='highlight-label'>{esc(label)}</div>"
        f"<div class='highlight-sub'>{esc(sub)}</div>"
        "</div>"
        for value, label, sub in cards
    )
    return (
        "<section id='one-cikanlar' class='highlights-section' aria-label='Öne çıkanlar'>"
        "<h2>Öne çıkanlar · v0.2.0 tanımlayıcı çalıştırması</h2>"
        f"<div class='highlights'>{body}</div>"
        "<p class='muted'>Bu sayılar tanımlayıcıdır; insan hakem doğrulaması yoktur ve "
        "tüm çıktılar <code>valid_for_inference: false</code> taşır.</p>"
        "</section>"
    )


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
                heading="v0.1.0 · Sentetik v1 sonuçları",
                description=(
                    "Bu deney yalnızca empati ölçümüne odaklanır. Uyum, kimlik doğrulama, "
                    "yanlış politika veya süreç doğruluğu gibi boyutlar kapsam dışıdır. "
                    "Değerlendirme, 12 senaryo × 5 empati kusuru = 60 dengeli çift "
                    "(120 çağrı) üzerinde yapılır."
                ),
            ),
            render_status_tables(summary, status, config, version_label="v0.1.0 · "),
            render_model_table(summary, heading="Model karşılaştırması (v0.1.0)"),
            render_defect_chart(summary, heading="Kusur türüne göre algılama (v0.1.0)"),
            render_subscales(summary, heading="Alt ölçek ve madde düzeyi (v0.1.0)"),
        ]
    )

    v2_sections = ""
    overview = ""
    links_v2 = ""
    if v2 is not None:
        v2_summary = v2["summary"]
        v2_status = v2["status"]
        v2_config = v2["config"]
        defect_names = _defect_names(v2_summary, use_dataset_labels=True)
        overview = render_version_overview(summary, v2_summary)
        v2_sections = "".join(
            [
                render_version_intro(
                    v2_summary,
                    version="v0.2.0",
                    heading="v0.2.0 · Yarı-sentetik/gerçekçi v2 sonuçları",
                    description=(
                        "v2 veri kümesi, gerçek müşteri şikayeti senaryolarından soyutlanarak "
                        "oluşturulmuş özgün vaka tohumları ve kural tabanlı ASR/diyalog gürültüsü "
                        "ile üretilmiş yarı-sentetik/gerçekçi derlemdir. 12 vaka tohumu × 5 gri "
                        "alan empati kusuru = 60 dengeli çift (120 çağrı) EAS-T v2 ile puanlanır."
                    ),
                    extra_html=(
                        "<p class='muted'>Karar modelleri beklenen değer, sohbet modelleri tam "
                        "sayı puan üretir; puan dağılımları doğrudan aynı ölçekte değildir. "
                        "Sonuçlar tanımlayıcıdır ve insan hakem doğrulaması yoktur.</p>"
                    ),
                ),
                render_status_tables(
                    v2_summary,
                    v2_status,
                    v2_config,
                    prefix="v2-",
                    version_label="v0.2.0 · ",
                ),
                render_model_table(
                    v2_summary,
                    prefix="v2-",
                    heading="Model karşılaştırması (v0.2.0 · yarı-sentetik v2)",
                    extra_note=(
                        "v2'de istenen dört modelin tamamı 120/120 görev tamamlamıştır; "
                        "yedek modeller çağrılmamıştır."
                    ),
                ),
                render_defect_chart(
                    v2_summary,
                    defect_names=defect_names,
                    prefix="v2-",
                    heading="Kusur türüne göre algılama (v0.2.0)",
                ),
                render_defect_table(
                    v2_summary,
                    defect_names,
                    prefix="v2-",
                    heading="Kusur türüne göre puan kırılımı (v0.2.0)",
                ),
                render_subscales(
                    v2_summary,
                    prefix="v2-",
                    heading="Alt ölçek ve madde düzeyi (v0.2.0)",
                ),
            ]
        )
        links_v2 = f"""
      <li><a href="{REPO_URL}/blob/main/docs/veri_karti.md">Veri kartı (v2)</a></li>
      <li><a href="{REPO_URL}/blob/main/docs/insan_hakem_protokolu.md">Kör insan hakem protokolü (v2)</a></li>
      <li><a href="{REPO_URL}/blob/main/rubrics/eas_t_transcript_v2.json">EAS-T v2 rubriği (JSON)</a></li>
      <li><a href="{REPO_URL}/blob/main/docs/results/ozet_v0.2.0.json">v0.2.0 özet JSON (<code>valid_for_inference: false</code>)</a></li>
      <li><a href="{REPO_URL}/blob/main/docs/results/satir_duzeyi_v0.2.0.jsonl">v0.2.0 satır düzeyi sonuçlar (JSONL)</a></li>
      <li><a href="{REPO_URL}/blob/main/docs/results/cift_analizi_v0.2.0.jsonl">v0.2.0 çift analizi (JSONL)</a></li>
      <li><a href="{REPO_URL}/blob/main/docs/results/model_durumu_v0.2.0.json">v0.2.0 model durumu (JSON)</a></li>
      <li><a href="{REPO_URL}/blob/main/docs/sonuclar/otomatik_ozet_v0.2.0.md">v0.2.0 otomatik özet (Markdown)</a></li>"""

    subtitle = (
        "EAS-T v0.1.0 (sentetik) ve EAS-T v2 (yarı-sentetik/gerçekçi) · kontrollü çift "
        "karşılaştırmaları · <code>valid_for_inference: false</code>"
        if v2 is not None
        else "EAS-T v0.1.0 · sentetik kontrollü çift karşılaştırması · <code>valid_for_inference: false</code>"
    )
    if v2 is not None:
        banner_body = (
            "v0.1.0 etiketleri sentetiktir; v0.2.0 verisi gerçek müşteri şikayeti "
            "senaryolarından soyutlanarak oluşturulmuş özgün vaka tohumları ve kural tabanlı "
            "ASR/diyalog gürültüsü ile üretilmiş yarı-sentetik/gerçekçi bir derlemdir; "
            "gerçek çağrı, müşteri veya şirket verisi içermez. EAS-T, özgün EDÖ'nün "
            "(Malakcıoğlu, 2022) 13 maddelik öz-bildirim yapısından türetilmiş, psikometrik "
            "olarak doğrulanmamış bir transkript uyarlamasıdır. İnsan hakem doğrulaması yoktur; "
            "bu pano gerçek çağrı performansı, insan hakem değerlendirmesi veya genellenebilir "
            "model sıralaması iddiası taşımaz; tüm çıktılar <code>valid_for_inference: false</code> taşır."
        )
        nav_html = (
            "<nav class='nav' aria-label='Bölümler'>"
            "<a href='#surumler'>Sürüm karşılaştırması</a>"
            "<a href='#v0.1.0'>v0.1.0 · sentetik v1</a>"
            "<a href='#v0.2.0'>v0.2.0 · yarı-sentetik v2</a>"
            "</nav>"
        )
        footer = "tr-empathy-bench · v0.1.0 + v0.2.0 · sentetik ve yarı-sentetik değerlendirme çalışmaları"
    else:
        banner_body = (
            "Tüm etiketler sentetiktir; EAS-T, özgün EDÖ'nün (Malakcıoğlu, 2022) 13 maddelik "
            "öz-bildirim yapısından türetilmiş, psikometrik olarak doğrulanmamış bir transkript "
            "uyarlamasıdır. Bu pano gerçek çağrı performansı, insan hakem değerlendirmesi veya "
            "genellenebilir model sıralaması iddiası taşımaz."
        )
        nav_html = ""
        footer = "tr-empathy-bench · v0.1.0 · sentetik değerlendirme çalışması"

    highlights = render_highlights(v2["summary"]) if v2 is not None else ""
    return f"""<!doctype html>
<html lang="tr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>EAS-T Empati Ölçüm Panosu · tr-empathy-bench</title>
<meta name="description" content="Türkçe çağrı transkriptlerinde empati ölçümü: EAS-T v0.1.0 (sentetik) ve EAS-T v2 (yarı-sentetik/gerçekçi) kontrollü çift karşılaştırmaları. Tüm çıktılar valid_for_inference: false taşır; insan hakem doğrulaması yoktur.">
<meta property="og:type" content="website">
<meta property="og:locale" content="tr_TR">
<meta property="og:title" content="EAS-T Empati Ölçüm Panosu · tr-empathy-bench">
<meta property="og:description" content="Türkçe çağrı transkriptlerinde empati ölçümü: sentetik v1 ve yarı-sentetik/gerçekçi v2 sonuçları, kusur kırılımları ve açık kaynak veri.">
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
header {{ background: linear-gradient(180deg, #ffffff 0%, #f8faff 100%); border-bottom: 1px solid var(--line); padding: 38px 24px 24px; }}
header .inner, main {{ max-width: 1180px; margin: 0 auto; }}
.eyebrow {{ margin: 0 0 8px; color: var(--teal); font-size: 0.78rem; font-weight: 700; letter-spacing: 0.08em; text-transform: uppercase; }}
h1 {{ margin: 0 0 8px; font-size: clamp(1.7rem, 3vw, 2.35rem); line-height: 1.18; letter-spacing: -0.02em; }}
h2 {{ margin: 0 0 10px; font-size: 1.32rem; letter-spacing: -0.01em; }}
h3 {{ margin: 0 0 12px; font-size: 1.02rem; }}
.subtitle {{ color: var(--muted); margin: 0; max-width: 820px; }}
.nav {{ display: flex; flex-wrap: wrap; gap: 8px; margin-top: 18px; }}
.nav a {{ color: var(--accent-dark); background: var(--accent-soft); border: 1px solid #d3e0f6; border-radius: 999px; padding: 5px 13px; font-size: 0.85rem; font-weight: 600; text-decoration: none; transition: background 0.15s ease, color 0.15s ease; }}
.nav a:hover, .nav a:focus-visible {{ background: var(--accent); border-color: var(--accent); color: #ffffff; }}
main {{ padding: 24px 24px 60px; }}
section {{ background: var(--panel); border: 1px solid var(--line); border-radius: 14px; padding: 22px; margin: 18px 0; box-shadow: var(--shadow); scroll-margin-top: 16px; }}
.banner {{ background: var(--warn-bg); color: var(--warn); border: 1px solid #f3d2bc; border-radius: 12px; padding: 13px 16px; margin: 0 0 18px; font-size: 0.93rem; }}
.version-intro {{ border-left: 4px solid var(--accent); }}
.version-intro:nth-of-type(2) {{ border-left-color: var(--teal); }}
.highlights-section {{ background: linear-gradient(135deg, #173a76 0%, #23509d 55%, #0f6b62 100%); border: none; color: #ffffff; }}
.highlights-section h2 {{ color: #ffffff; }}
.highlights-section .muted {{ color: #d7e4fa; }}
.highlights-section code {{ background: rgba(255, 255, 255, 0.16); color: #ffffff; }}
.highlights {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(190px, 1fr)); gap: 12px; margin: 16px 0 6px; }}
.highlight {{ background: rgba(255, 255, 255, 0.12); border: 1px solid rgba(255, 255, 255, 0.2); border-radius: 12px; padding: 16px; }}
.highlight-value {{ font-size: 1.65rem; font-weight: 750; letter-spacing: -0.02em; line-height: 1.2; }}
.highlight-label {{ font-size: 0.86rem; font-weight: 600; margin-top: 4px; }}
.highlight-sub {{ font-size: 0.78rem; color: #d7e4fa; margin-top: 2px; }}
.kpis {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(165px, 1fr)); gap: 12px; margin: 18px 0; }}
.kpi {{ background: var(--panel); border: 1px solid var(--line); border-radius: 12px; padding: 15px 16px; }}
.kpi-value {{ font-size: 1.75rem; font-weight: 750; color: var(--accent); letter-spacing: -0.02em; }}
.kpi-label {{ color: var(--muted); font-size: 0.86rem; }}
.table-wrap {{ overflow-x: auto; margin: 10px 0 4px; border: 1px solid var(--line-soft); border-radius: 10px; }}
table {{ width: 100%; border-collapse: collapse; font-size: 0.89rem; }}
caption {{ text-align: left; font-weight: 600; margin: 4px 0 8px; color: var(--muted); }}
th, td {{ border-bottom: 1px solid var(--line-soft); padding: 9px 11px; text-align: left; vertical-align: top; }}
tr:last-child td {{ border-bottom: none; }}
th {{ background: #f2f6fb; font-weight: 650; color: #2b3a50; white-space: nowrap; }}
tbody tr:hover td {{ background: #f8fafd; }}
td.num, th.num {{ text-align: right; font-variant-numeric: tabular-nums; white-space: nowrap; }}
code {{ font-family: ui-monospace, SFMono-Regular, Consolas, monospace; font-size: 0.84em; background: #eef2f8; padding: 1px 5px; border-radius: 4px; }}
.muted {{ color: var(--muted); font-size: 0.9rem; }}
.badge {{ display: inline-block; padding: 2px 9px; border-radius: 999px; font-size: 0.79rem; font-weight: 650; }}
.badge-unavailable {{ background: var(--warn-bg); color: var(--warn); }}
.badge-ok {{ background: var(--ok-bg); color: var(--ok); }}
.chart-grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(330px, 1fr)); gap: 14px; }}
.chart-card {{ border: 1px solid var(--line); border-radius: 12px; padding: 15px; background: #fcfdff; }}
.bar-row {{ display: grid; grid-template-columns: 185px 1fr 92px; align-items: center; gap: 8px; margin: 9px 0; font-size: 0.84rem; }}
.bar-label {{ color: var(--muted); }}
.bar-track {{ background: #e9eef6; border-radius: 999px; height: 10px; overflow: hidden; }}
.bar-fill {{ background: linear-gradient(90deg, var(--accent) 0%, #3d7bcc 100%); height: 100%; border-radius: 999px; }}
.bar-value {{ text-align: right; font-variant-numeric: tabular-nums; white-space: nowrap; }}
details {{ border-top: 1px solid var(--line); margin-top: 12px; padding-top: 10px; }}
summary {{ cursor: pointer; font-weight: 650; }}
.links a {{ color: var(--accent); }}
.links li {{ margin: 3px 0; }}
footer {{ color: var(--muted); font-size: 0.84rem; text-align: center; margin-top: 26px; padding: 0 16px 32px; }}
@media (max-width: 640px) {{ .bar-row {{ grid-template-columns: 1fr; gap: 2px; }} .bar-value {{ text-align: left; }} header {{ padding: 26px 18px 18px; }} main {{ padding: 18px 16px 44px; }} section {{ padding: 17px; }} }}
@media print {{ header {{ background: #ffffff; }} section {{ box-shadow: none; break-inside: avoid; }} .highlights-section {{ background: #173a76; -webkit-print-color-adjust: exact; print-color-adjust: exact; }} }}
</style>
</head>
<body>
<header>
  <div class="inner">
    <p class="eyebrow">Açık kaynak · Türkçe çevrimiçi empati ölçümü</p>
    <h1>Türkçe Çağrı Transkriptlerinde Empati Ölçümü</h1>
    <p class="subtitle">{subtitle}</p>
    {nav_html}
  </div>
</header>
<main>
  <div class="banner">
    <strong>Yöntemsel uyarı:</strong> {banner_body}
  </div>

  {highlights}
  {overview}
  {v1_sections}
  {v2_sections}

  <section id="yontem" class="links">
    <h2>Yöntem, sınırlılıklar ve belgeler</h2>
    <ul>
      <li><a href="{REPO_URL}/blob/main/docs/makale.md">Makale (Türkçe)</a></li>
      <li><a href="{REPO_URL}/blob/main/docs/veri_karti.md">Veri kartı</a></li>
      <li><a href="{REPO_URL}/blob/main/rubrics/eas_2022.json">Özgün EDÖ 2022 maddeleri (JSON)</a></li>
      <li><a href="{REPO_URL}/blob/main/rubrics/eas_t_transcript_v1.json">EAS-T transkript rubriği v1 (JSON)</a></li>
      <li><a href="{REPO_URL}/blob/main/docs/results/ozet_v0.1.0.json">v0.1.0 özet JSON (<code>valid_for_inference: false</code>)</a></li>
      <li><a href="{REPO_URL}/blob/main/docs/results/satir_duzeyi_v0.1.0.jsonl">v0.1.0 satır düzeyi sonuçlar (JSONL)</a></li>{links_v2}
      <li><a href="{REPO_URL}">Depo ana sayfası</a></li>
    </ul>
    <p class="muted">EAS-T puanı: 13 maddenin toplamı (13–65), ters madde yok; raporlama için
    0–100 dönüşümü: <code>((toplam - 13) / 52) × 100</code>. Alt ölçekler: SI (1, 4, 10, 12),
    CB (2, 5, 6, 8, 11), EI (3, 7, 9, 13).</p>
  </section>
</main>
<footer>{footer}</footer>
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
