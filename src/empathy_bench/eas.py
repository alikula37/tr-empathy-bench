"""EAS-T: 2022 EDÖ'nün 13 maddelik yapısının transkript uyarlaması."""

from __future__ import annotations

import json
from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path
from typing import Any

SUBSCALE_NAMES_TR: dict[str, str] = {
    "SI": "Sosyal Etkileşim",
    "CB": "Bilişsel Davranış",
    "EI": "Duygusal Özdeşim",
}

ITEM_SUBSCALES: dict[str, tuple[str, ...]] = {
    "SI": ("item_01", "item_04", "item_10", "item_12"),
    "CB": ("item_02", "item_05", "item_06", "item_08", "item_11"),
    "EI": ("item_03", "item_07", "item_09", "item_13"),
}

ITEM_IDS: tuple[str, ...] = tuple(f"item_{number:02d}" for number in range(1, 14))
SUBSCALE_MIN: dict[str, int] = {"SI": 1, "CB": 1, "EI": 1}
TOTAL_MIN = 13
TOTAL_MAX = 65


def validate_item_scores(scores: Mapping[str, float]) -> None:
    missing = set(ITEM_IDS) - set(scores)
    extra = set(scores) - set(ITEM_IDS)
    if missing:
        raise ValueError(f"Eksik maddeler: {sorted(missing)}")
    if extra:
        raise ValueError(f"Bilinmeyen maddeler: {sorted(extra)}")
    for item_id, value in scores.items():
        if not isinstance(value, (int, float)) or isinstance(value, bool):
            raise ValueError(f"{item_id} sayısal olmalı, alınan: {value!r}")
        if not 1.0 <= float(value) <= 5.0:
            raise ValueError(f"{item_id} 1-5 arasında olmalı, alınan: {value!r}")


def compute_scores(scores: Mapping[str, float]) -> dict[str, Any]:
    """EDÖ'nün toplama formülünü EAS-T madde puanlarına uygular.

    Ters puanlama yoktur. Alt ölçek puanları ilgili maddelerin toplamı,
    toplam puan 13 maddenin toplamıdır. 0-100 normalize puanı yalnızca
    raporlamayı kolaylaştırmak için doğrusal dönüşümle hesaplanır.
    """
    validate_item_scores(scores)
    subscales = {
        name: round(sum(float(scores[item_id]) for item_id in members), 4)
        for name, members in ITEM_SUBSCALES.items()
    }
    total = round(sum(float(scores[item_id]) for item_id in ITEM_IDS), 4)
    normalized = round(((total - TOTAL_MIN) / (TOTAL_MAX - TOTAL_MIN)) * 100.0, 4)
    return {
        "subscales": subscales,
        "subscale_names_tr": dict(SUBSCALE_NAMES_TR),
        "total": total,
        "normalized_100": normalized,
        "item_scores": {item_id: round(float(scores[item_id]), 4) for item_id in ITEM_IDS},
    }


def score_items_from_weighted_labels(
    item_probabilities: Mapping[str, Mapping[int, float]],
) -> dict[str, float]:
    """Karar modeli olasılıklarını 1-5 etiketli beklenen puana çevirir."""
    result: dict[str, float] = {}
    for item_id in ITEM_IDS:
        probabilities = item_probabilities.get(item_id, {})
        if not probabilities:
            raise ValueError(f"{item_id} için olasılık dağılımı yok")
        if set(probabilities) - {1, 2, 3, 4, 5}:
            raise ValueError(f"{item_id} olasılık etiketleri 1-5 olmalı")
        total_probability = sum(probabilities.values())
        if abs(total_probability - 1.0) > 5e-3:
            raise ValueError(f"{item_id} olasılıkları toplamı {total_probability:.4f}, 1 olmalı")
        result[item_id] = round(
            sum(label * probability for label, probability in probabilities.items()), 4
        )
    return result


@dataclass(frozen=True)
class EasItem:
    id: str
    eas_number: int
    subscale: str
    original_tr: str
    text_tr: str
    description: str
    anchors: dict[int, str]


@dataclass(frozen=True)
class EasRubric:
    version: str
    status: str
    valid_for_inference: bool
    items: tuple[EasItem, ...]
    subscales: dict[str, tuple[str, ...]]
    instructions: tuple[str, ...]
    global_notes: tuple[str, ...]

    @property
    def item_ids(self) -> tuple[str, ...]:
        return tuple(item.id for item in self.items)


def load_rubric(path: str | Path) -> EasRubric:
    payload = json.loads(Path(path).read_text(encoding="utf-8"))
    items: list[EasItem] = []
    for raw in payload["items"]:
        anchors = {int(key): str(value) for key, value in raw["anchors"].items()}
        if sorted(anchors) != [1, 2, 3, 4, 5]:
            raise ValueError(f"{raw['id']} için 1-5 arası tüm çıpalar tanımlanmalı")
        items.append(
            EasItem(
                id=str(raw["id"]),
                eas_number=int(raw["eas_number"]),
                subscale=str(raw["subscale"]),
                original_tr=str(raw["original_tr"]),
                text_tr=str(raw["text_tr"]),
                description=str(raw.get("description", "")),
                anchors=anchors,
            )
        )
    if len(items) != 13:
        raise ValueError(f"EAS-T 13 madde içermeli, {len(items)} bulundu")
    ids = [item.id for item in items]
    if len(ids) != len(set(ids)):
        raise ValueError("Madde kimlikleri benzersiz olmalı")
    subscales = {}
    for name, raw_members in payload["subscales"].items():
        members = raw_members["items"] if isinstance(raw_members, dict) else raw_members
        subscales[name] = tuple(str(item_id) for item_id in members)
    if set(subscales) != {"SI", "CB", "EI"}:
        raise ValueError("Alt ölçekler SI, CB ve EI olmalı")
    if sorted(ids) != sorted(item_id for members in subscales.values() for item_id in members):
        raise ValueError("Alt ölçek üyelikleri 13 maddeyi tam olarak kapsamalı")
    return EasRubric(
        version=str(payload["version"]),
        status=str(payload.get("status", "")),
        valid_for_inference=bool(payload.get("valid_for_inference", False)),
        items=tuple(items),
        subscales=subscales,
        instructions=tuple(payload.get("instructions", [])),
        global_notes=tuple(payload.get("global_notes", [])),
    )


def format_items_for_prompt(rubric: EasRubric) -> str:
    blocks = []
    for item in rubric.items:
        anchors = "\n".join(f"  {score}: {text}" for score, text in sorted(item.anchors.items()))
        blocks.append(
            f"- {item.id} [{item.subscale}] {item.text_tr}\n"
            f"  Ölçek maddesi {item.eas_number}: {item.original_tr}\n{anchors}"
        )
    return "\n".join(blocks)
