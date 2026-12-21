from __future__ import annotations

import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _load_dashboard_module():
    spec = importlib.util.spec_from_file_location(
        "build_dashboard", ROOT / "scripts" / "build_dashboard.py"
    )
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_dashboard_html_is_turkish_and_marks_non_inference() -> None:
    module = _load_dashboard_module()
    summary = json.loads(
        (ROOT / "docs" / "results" / "ozet_v0.1.0.json").read_text(encoding="utf-8")
    )
    status = json.loads(
        (ROOT / "docs" / "results" / "model_durumu_v0.1.0.json").read_text(encoding="utf-8")
    )
    config = json.loads((ROOT / "configs" / "models.json").read_text(encoding="utf-8"))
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


def test_dashboard_combines_v1_and_v2_results_when_available() -> None:
    module = _load_dashboard_module()
    results = ROOT / "docs" / "results"
    summary = json.loads((results / "ozet_v0.1.0.json").read_text(encoding="utf-8"))
    status = json.loads((results / "model_durumu_v0.1.0.json").read_text(encoding="utf-8"))
    config = json.loads((ROOT / "configs" / "models.json").read_text(encoding="utf-8"))
    v2_summary = json.loads((results / "ozet_v0.2.0.json").read_text(encoding="utf-8"))
    v2_status = json.loads((results / "model_durumu_v0.2.0.json").read_text(encoding="utf-8"))
    v2_config = json.loads((ROOT / "configs" / "models_v2.json").read_text(encoding="utf-8"))
    html_text = module.render_dashboard(
        summary,
        status,
        config,
        v2={"summary": v2_summary, "status": v2_status, "config": v2_config},
    )
    assert "Sürüm karşılaştırması" in html_text
    assert "v0.1.0 · Sentetik v1 sonuçları" in html_text
    assert "v0.2.0 · Yarı-sentetik/gerçekçi v2 sonuçları" in html_text
    assert "Model karşılaştırması (v0.2.0 · yarı-sentetik v2)" in html_text
    assert "Kusur türüne göre puan kırılımı (v0.2.0)" in html_text
    assert "Alt ölçek ve madde düzeyi (v0.2.0)" in html_text
    assert "Duygusal zirvede yalnızca prosedür okuma" in html_text
    for label in ("Gemini Decision 1", "Jev 1.14", "Hy4 flash", "MiMo-V2.6-Flash"):
        assert label in html_text
    for key in v2_config["requested"]:
        assert f"<code>{key}</code>" in html_text
    assert "valid_for_inference: false" in html_text
    assert ("C:" + chr(92) + "Users") not in html_text
    assert "http://" not in html_text


def test_committed_dashboard_shows_both_versions() -> None:
    html_text = (ROOT / "docs" / "index.html").read_text(encoding="utf-8")
    assert "Sürüm karşılaştırması" in html_text
    assert "v0.1.0 · Sentetik v1 sonuçları" in html_text
    assert "v0.2.0 · Yarı-sentetik/gerçekçi v2 sonuçları" in html_text
    for label in ("Gemini Decision 1", "Jev 1.14", "Hy4 flash", "MiMo-V2.6-Flash"):
        assert label in html_text
    assert "Kusur türüne göre puan kırılımı (v0.2.0)" in html_text
    assert "valid_for_inference: false" in html_text


def test_dashboard_caveats_reflect_actual_runs() -> None:
    html_text = (ROOT / "docs" / "index.html").read_text(encoding="utf-8")
    assert "planlanan model" not in html_text
    assert "İstenen dört modelden bir kısmı" not in html_text
    assert "İstenen modellerin tamamı" in html_text
    assert "kota/erişim engeli nedeniyle çalıştırılamamıştır" in html_text
    assert "480 satırlık tanımlayıcı çalıştırmaya dayanır" in html_text
    assert "yedek model çalıştırılmamıştır" in html_text
