from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONFIG_PATH = ROOT / "configs" / "models_v2.json"


def _config() -> dict:
    return json.loads(CONFIG_PATH.read_text(encoding="utf-8"))


def test_v2_model_roster_replaces_glm_and_qwen() -> None:
    config = _config()
    assert config["version"] == "model_listesi_v2"
    assert config["status"] == "calistirildi"
    assert config["valid_for_inference"] is False
    assert config["human_validation"] is False
    assert config["requested"] == [
        "gemini_decision_1",
        "jev_1_14",
        "hy4_flash",
        "mimo_v2_6_flash",
    ]
    assert "glm_5_3_flash" not in config["requested"]
    assert "qwen3_8_flash" not in config["requested"]
    assert "glm_5_3_flash" not in {model["key"] for model in config["models"]}
    assert "qwen3_8_flash" not in {model["key"] for model in config["models"]}


def test_v2_model_entries_and_exact_ids() -> None:
    config = _config()
    models = {model["key"]: model for model in config["models"]}
    assert set(models) == {
        "gemini_decision_1",
        "jev_1_14",
        "hy4_flash",
        "mimo_v2_6_flash",
        "jev_1_13_free",
        "subq_savant_1_4_free",
    }
    assert models["hy4_flash"]["provider_id"] == "opencode-go"
    assert models["hy4_flash"]["model_id"] == "hy4-flash"
    assert models["hy4_flash"]["api"] == "text"
    assert models["hy4_flash"]["role"] == "chat"
    assert models["mimo_v2_6_flash"]["provider_id"] == "opencode-go"
    assert models["mimo_v2_6_flash"]["model_id"] == "mimo-v2.6-flash"
    assert models["mimo_v2_6_flash"]["api"] == "text"
    assert models["mimo_v2_6_flash"]["role"] == "chat"
    for key in config["requested"]:
        assert models[key]["status"] == "calistirildi"
        assert models[key]["fallback_for"] is None
    for key in config["fallbacks"]:
        assert models[key]["status"] == "calistirilmadi"
        assert models[key]["fallback_for"]


def test_v2_model_run_artifacts_exist_and_are_flagged() -> None:
    config = _config()
    assert (ROOT / config["dataset"]).is_file()
    assert (ROOT / config["rubric"]).is_file()
    run = config["run"]
    assert run["valid_for_inference"] is False
    assert (ROOT / run["rows"]).is_file()
    assert (ROOT / run["status"]).is_file()
    assert (ROOT / run["summary"]).is_file()
    assert (ROOT / run["pairwise"]).is_file()
    assert (ROOT / run["raw_dir"]).is_dir()
