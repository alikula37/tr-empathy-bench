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
