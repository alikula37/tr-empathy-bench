"""EAS-T için sohbet modeli istemi ve karar modeli yükü üreticileri."""

from __future__ import annotations

import json

from empathy_bench.eas import EasRubric, format_items_for_prompt

SYSTEM_PROMPT_TR = (
    "Sen Türkçe çağrı transkriptlerinde empati puanlaması yapan bir değerlendiricisin. "
    "Yalnızca EAS-T maddelerini puanlarsın. Kanıt yoksa düşük puan verirsin; "
    "boş teselli, abartılı vaat ve ezberlenmiş nezaket ifadeleri tek başına yüksek puan getirmez. "
    "Transkript otomatik konuşma tanıma (ASR) çıktısı olabilir; imla, noktalama, büyük/küçük harf "
    "ve dolgu sözcükleri empati puanını düşürmez, anlamı ve sözlü edimi değerlendirirsin. "
    "Müşterinin korunan özelliklerini tahmin etmezsin. Yalnızca JSON döndürürsün."
)

SPEAKERS = {"customer": "MÜŞTERİ", "agent": "AJAN"}


def _turn_field(turn: dict | object, name: str, default: object = None) -> object:
    if isinstance(turn, dict):
        return turn.get(name, default)
    return getattr(turn, name, default)


def format_transcript(turns: list[dict] | list[object]) -> str:
    lines: list[str] = []
    for turn in turns:
        role = str(_turn_field(turn, "role", "") or "")
        text = str(_turn_field(turn, "text", "") or "")
        timestamp = _turn_field(turn, "timestamp")
        speaker_override = _turn_field(turn, "speaker")
        speaker = str(speaker_override) if speaker_override else SPEAKERS.get(role, role.upper())
        if timestamp:
            lines.append(f"[{timestamp}] {speaker}: {text}")
        else:
            lines.append(f"{speaker}: {text}")
    return "\n".join(lines)


def _instructions_text(rubric: EasRubric) -> str:
    instructions = "\n".join(f"- {item}" for item in rubric.instructions)
    notes = "\n".join(f"- {note}" for note in rubric.global_notes)
    return f"KURALLAR:\n{instructions}\n\nGENEL NOTLAR:\n{notes}"


def build_chat_prompt(rubric: EasRubric, transcript: str) -> str:
    items = format_items_for_prompt(rubric)
    schema = {
        "items": {item_id: "1-5 arası tam sayı" for item_id in rubric.item_ids},
        "evidence": {item_id: "kısa alıntı veya gerekçe" for item_id in rubric.item_ids},
    }
    return f"""{SYSTEM_PROMPT_TR}

RUBRİK: {rubric.version} ({rubric.status})

{_instructions_text(rubric)}

MADDELER:
{items}

GÖRÜŞME:
{transcript}

Yalnızca aşağıdaki şemaya uygun JSON döndür; kod bloğu veya ek açıklama ekleme:
{json.dumps(schema, ensure_ascii=False, indent=2)}
"""


def build_chat_batch_prompt(
    rubric: EasRubric,
    cases: list[tuple[str, str]],
) -> str:
    """Birden çok görüşmeyi tek sohbet çağrısında puanlamak için kısa istem."""
    items = format_items_for_prompt(rubric)
    blocks = [f"### GÖRÜŞME {task_id}\n{transcript}" for task_id, transcript in cases]
    body = "\n\n".join(blocks)
    skeleton = {item_id: "1-5 arası tam sayı" for item_id in rubric.item_ids}
    schema = {"results": {task_id: skeleton for task_id, _ in cases}}
    return f"""{SYSTEM_PROMPT_TR}

RUBRİK: {rubric.version} ({rubric.status})

{_instructions_text(rubric)}

MADDELER:
{items}

Her görüşmeyi bağımsız değerlendir; yalnızca transkriptteki kanıta dayan.

{body}

Yalnızca aşağıdaki şemaya uygun JSON döndür; her görüşme kimliği için 13 maddenin
tamamını 1-5 arası tam sayı olarak ver. Kod bloğu veya ek açıklama ekleme:
{json.dumps(schema, ensure_ascii=False, indent=2)}
"""


def build_decision_payload(
    rubric: EasRubric,
    transcript: str,
    provider_id: str,
    model_id: str,
) -> dict:
    items = format_items_for_prompt(rubric)
    evidence = f"""RUBRİK: {rubric.version} ({rubric.status})

{_instructions_text(rubric)}

MADDELER:
{items}

GÖRÜŞME:
{transcript}
"""
    questions = []
    for item in rubric.items:
        questions.append(
            {
                "type": "score",
                "name": item.id,
                "instructions": (
                    f"{item.text_tr} Açıklama: {item.description} "
                    "Yalnızca transkriptteki kanıta dayan; boş teselli veya abartılı vaadi "
                    "empati sayma."
                ),
                "levels": [
                    {"label": str(score), "description": text}
                    for score, text in sorted(item.anchors.items())
                ],
            }
        )
    return {
        "model": {"providerID": provider_id, "id": model_id},
        "input": [{"type": "text", "text": evidence}],
        "questions": questions,
    }
