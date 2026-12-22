from __future__ import annotations

import importlib.util
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "docs" / "results"


def _load_dashboard_module():
    spec = importlib.util.spec_from_file_location(
        "build_dashboard", ROOT / "scripts" / "build_dashboard.py"
    )
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _load_inputs():
    summary = json.loads((RESULTS / "ozet_v0.1.0.json").read_text(encoding="utf-8"))
    status = json.loads((RESULTS / "model_durumu_v0.1.0.json").read_text(encoding="utf-8"))
    config = json.loads((ROOT / "configs" / "models.json").read_text(encoding="utf-8"))
    v2_summary = json.loads((RESULTS / "ozet_v0.2.0.json").read_text(encoding="utf-8"))
    v2_status = json.loads((RESULTS / "model_durumu_v0.2.0.json").read_text(encoding="utf-8"))
    v2_config = json.loads((ROOT / "configs" / "models_v2.json").read_text(encoding="utf-8"))
    return summary, status, config, v2_summary, v2_status, v2_config


def _render_full_dashboard() -> tuple[str, dict]:
    module = _load_dashboard_module()
    summary, status, config, v2_summary, v2_status, v2_config = _load_inputs()
    html_text = module.render_dashboard(
        summary,
        status,
        config,
        v2={"summary": v2_summary, "status": v2_status, "config": v2_config},
    )
    return html_text, v2_summary


def test_dashboard_html_is_turkish_and_marks_non_inference() -> None:
    module = _load_dashboard_module()
    summary, status, config, *_ = _load_inputs()
    html_text = module.render_dashboard(summary, status, config)
    assert html_text.startswith("<!doctype html>")
    assert '<html lang="tr">' in html_text
    assert "valid_for_inference: false" in html_text
    assert "EAS-T" in html_text
    assert "İstenen modeller" in html_text
    assert "Model karşılaştırması" in html_text
    for key in config["requested"]:
        assert key in html_text
    assert ("C:" + chr(92) + "Users") not in html_text
    assert "http://" not in html_text
    assert "v0.2.0 · Yarı-sentetik" not in html_text


def test_dashboard_combines_current_v2_and_archived_v1_results() -> None:
    html_text, v2_summary = _render_full_dashboard()
    _, _, _, _, v2_status, v2_config = _load_inputs()

    # Güncel çalışma ana akışta ve tüm tablo/grafik başlıklarıyla birlikte.
    assert "Güncel çalışma · yarı-sentetik/gerçekçi veri (Aralık 2026)" in html_text
    assert "Güncel çalışma özeti" in html_text
    assert "Model karşılaştırması" in html_text
    assert "Kusur türüne göre ayrım" in html_text
    assert "Kusur türüne göre puan kırılımı" in html_text
    assert "Alt ölçek ve madde düzeyi" in html_text
    assert "Duygusal zirvede yalnızca prosedür okuma" in html_text
    for label in (
        "Gemini Decision 1",
        "Jev 1.14",
        "Hy4 flash",
        "MiMo-V2.6-Flash",
    ):
        assert label in html_text
    for key in v2_config["requested"]:
        assert f"<code>{key}</code>" in html_text
    for key in v2_status.get("models", {}):
        assert key in html_text or key in v2_config["requested"]

    # Hero istatistikleri v2 özetinden dinamik üretilir.
    assert f"{v2_summary['n_models']} dil modeli" in html_text
    assert f"{v2_summary['n_pairs']} çift" in html_text
    assert "eşleştirilmiş görüşme" in html_text
    assert "5 kusur türü" in html_text
    assert "temiz sürüme daha yüksek puan" in html_text
    assert "başarı oranı değil" in html_text

    # v1 sonuçları yalnızca sayfa sonundaki katlanmış arşivde korunur.
    assert "Arşiv: ilk pilot çalışma" in html_text
    assert "İlk pilot çalışmanın (v0.1.0) sonuçlarını göster" in html_text
    assert "Model karşılaştırması (v0.1.0)" in html_text
    assert "Kusur türüne göre ayrım (v0.1.0)" in html_text
    assert "Alt ölçek ve madde düzeyi (v0.1.0)" in html_text
    for label in ("Jev 1.13 Free", "SubQ Savant 1.4 Free"):
        assert label in html_text

    assert "valid_for_inference: false" in html_text
    assert ("C:" + chr(92) + "Users") not in html_text
    assert "http://" not in html_text


def test_main_flow_tells_only_current_study_story() -> None:
    html_text, _ = _render_full_dashboard()
    assert 'id="arsiv"' in html_text
    main_flow, archive = html_text.split('id="arsiv"', 1)

    # Ana anlatıda v0.1.0 anlatısı, sürüm kıyası veya ham teknik bayrak yok.
    narrative = main_flow.split('id="teknik-ayrintilar"', 1)[0]
    assert "v0.1.0" not in main_flow
    assert "İlk çalışmada" not in main_flow
    assert "Birinci çalışma" not in main_flow
    assert "Sürüm karşılaştırması" not in main_flow
    assert "valid_for_inference: false" not in narrative
    assert "v0.1.0 özet JSON" not in main_flow
    assert "EAS-T v1" not in main_flow

    # Ham bayrak ve şema terimleri yalnızca katlanmış teknik ayrıntılarda.
    assert "Teknik ayrıntılar ve ön uyarılar" in main_flow
    assert "valid_for_inference: false" in html_text.split('id="teknik-ayrintilar"', 1)[1]
    assert "human_validation: false" in html_text

    # Arşiv ikincil ve katlanmış bir bölüm olarak v1'i korur.
    assert "Arşiv: ilk pilot çalışma" in archive
    assert "<details>" in archive
    assert "v0.1.0" in archive
    assert "İlk çalışmada istenen dört model sağlayıcı kota sınırına takıldı" in archive
    assert "iki erişilebilir yedek modelden" in archive


def test_dashboard_hero_and_friendly_caveats() -> None:
    html_text, _ = _render_full_dashboard()
    plain = re.sub(r"\s+", " ", html_text)
    main_flow = html_text.split('id="arsiv"', 1)[0]
    assert "Yapay zekâ empati puanı verdiğinde gerçekten neyi ölçer?" in main_flow
    assert "Nasıl okunmalı?" in main_flow
    assert "doğruluk ya da başarı oranı değildir" in plain
    assert "gerçek çağrı performansı" in main_flow
    assert "bağımsız insan uzmanlarca doğrulanmamıştır" in main_flow
    assert (
        "Bu sonuçlar gerçek çağrı performansı veya insan hakem doğrulaması değildir; "
        "akademik çıkarım için doğrulanmamıştır." in main_flow
    )
    assert "gerçek çağrı, müşteri veya şirket verisi yoktur" in main_flow
    assert "bağımsız insan uzman doğrulaması yoktur" in main_flow
    assert "insan hakem doğrulaması yoktur" not in main_flow
    assert "<h1>Türkçe Çağrı Transkriptlerinde Empati Ölçümü</h1>" not in main_flow
    assert main_flow.count("<h1>") == 1


def test_committed_dashboard_shows_current_study_and_archive() -> None:
    html_text = (ROOT / "docs" / "index.html").read_text(encoding="utf-8")
    assert "Güncel çalışma · yarı-sentetik/gerçekçi veri (Aralık 2026)" in html_text
    assert "Güncel çalışma özeti" in html_text
    assert "Model karşılaştırması" in html_text
    assert "Kusur türüne göre puan kırılımı" in html_text
    assert "Alt ölçek ve madde düzeyi" in html_text
    for label in (
        "Gemini Decision 1",
        "Jev 1.14",
        "Hy4 flash",
        "MiMo-V2.6-Flash",
    ):
        assert label in html_text
    assert "Arşiv: ilk pilot çalışma" in html_text
    assert "valid_for_inference: false" in html_text
    main_flow = html_text.split('id="arsiv"', 1)[0]
    assert "v0.1.0" not in main_flow
    assert "İkinci çalışma" not in main_flow
    visible_main = main_flow.split('id="teknik-ayrintilar"', 1)[0]
    visible_main = visible_main.split("<body>", 1)[1]
    visible_text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", visible_main))
    assert "v0.2.0" not in visible_text
    assert "valid_for_inference" not in visible_text


def test_dashboard_caveats_reflect_actual_runs() -> None:
    html_text, _ = _render_full_dashboard()
    main_flow, archive = html_text.split('id="arsiv"', 1)
    assert "planlanan model" not in html_text
    assert "İstenen dört modelden bir kısmı" not in html_text
    assert "kota/erişim engeli nedeniyle çalıştırılamamıştır" not in html_text
    assert "kota/erişim engeli" not in html_text
    # Güncel çalışma uyarısı düz Türkçe; ham teknik bayraklar yalnızca teknik bölümde.
    visible = main_flow.split('id="teknik-ayrintilar"', 1)[0]
    assert "bağımsız insan uzman doğrulaması yoktur" in visible
    assert "yedek model çalıştırılmamıştır" in visible
    assert "tanımlayıcı" not in visible
    # v1 arşivindeki caveat düz Türkçe ve tarihsel olguları korur.
    assert (
        "İlk çalışmada istenen dört model sağlayıcı kota sınırına takıldı; "
        "sonuçlar iki erişilebilir yedek modelden"
    ) in archive
    assert "İstenen modellerin tamamı" not in archive
