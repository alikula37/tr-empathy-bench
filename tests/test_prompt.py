from __future__ import annotations

import json
from pathlib import Path

from empathy_bench.eas import load_rubric
from empathy_bench.prompt import (
    SYSTEM_PROMPT_TR,
    build_chat_batch_prompt,
    build_decision_payload,
    format_transcript,
)
from empathy_bench.scoring import parse_chat_batch_response

ROOT = Path(__file__).resolve().parents[1]


def _rubric():
    return load_rubric(ROOT / "rubrics" / "eas_t_transcript_v1.json")


def test_chat_batch_prompt_lists_tasks_and_schema() -> None:
    prompt = build_chat_batch_prompt(
        _rubric(),
        [
            ("pair_0000_clean", "MÜŞTERİ: merhaba\nAJAN: merhaba"),
            ("pair_0000_defect", "MÜŞTERİ: merhaba"),
        ],
    )
    assert "pair_0000_clean" in prompt
    assert "pair_0000_defect" in prompt
    assert '"results"' in prompt
    assert "item_13" in prompt


def test_decision_payload_has_13_score_questions() -> None:
    rubric = _rubric()
    payload = build_decision_payload(
        rubric,
        "MÜŞTERİ: yardım edin\nAJAN: anlıyorum.",
        provider_id="opencode",
        model_id="ornek-model",
    )
    assert payload["model"] == {"providerID": "opencode", "id": "ornek-model"}
    assert len(payload["questions"]) == 13
    assert all(question["type"] == "score" for question in payload["questions"])
    assert [level["label"] for level in payload["questions"][0]["levels"]] == [
        "1",
        "2",
        "3",
        "4",
        "5",
    ]
    assert payload["input"][0]["type"] == "text"


def test_system_prompt_has_asr_tolerance() -> None:
    assert "ASR" in SYSTEM_PROMPT_TR
    assert "imla" in SYSTEM_PROMPT_TR.lower()
    assert "noktalama" in SYSTEM_PROMPT_TR.lower()


def test_format_transcript_supports_timestamps_and_speaker() -> None:
    transcript = format_transcript(
        [
            {
                "timestamp": "00:12",
                "speaker": "MÜŞTERİ",
                "role": "customer",
                "text": "merhaba",
            },
            {"timestamp": "00:18", "role": "agent", "text": "buyurun"},
        ]
    )
    assert transcript == "[00:12] MÜŞTERİ: merhaba\n[00:18] AJAN: buyurun"
    assert format_transcript([{"role": "customer", "text": "eski biçim"}]) == (
        "MÜŞTERİ: eski biçim"
    )


def test_v2_rubric_prompt_mentions_turn_taking() -> None:
    rubric = load_rubric(ROOT / "rubrics" / "eas_t_transcript_v2.json")
    prompt = build_chat_batch_prompt(rubric, [("ornek", "MÜŞTERİ: merhaba")])
    assert "sözünü kes" in prompt.lower()
    assert "monolog" in prompt.lower()
    assert "ASR" in prompt


def test_parse_chat_batch_response() -> None:
    task_ids = ["pair_0000_clean", "pair_0000_defect"]
    payload = {
        "results": {
            task_id: {f"item_{number:02d}": 3 for number in range(1, 14)} for task_id in task_ids
        }
    }
    parsed = parse_chat_batch_response(json.dumps(payload), task_ids)
    assert set(parsed) == set(task_ids)
    assert parsed["pair_0000_clean"]["item_01"] == 3.0

    payload["results"]["pair_0000_defect"]["item_01"] = 7
    try:
        parse_chat_batch_response(json.dumps(payload), task_ids)
    except ValueError as exc:
        assert "1-5" in str(exc) or "1.0 <= float" in str(exc)
    else:
        raise AssertionError("geçersiz puan kabul edildi")
