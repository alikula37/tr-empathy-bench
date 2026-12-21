"""Gerçekçi, yarı-sentetik Türkçe çağrı çiftleri üretimi.

Veri, özgün ve PII maskeli 12 yerel vaka tohumundan deterministik olarak
türetilir. Tohumlar gerçek müşteri şikâyeti örüntülerinden soyutlanmıştır;
hiçbir gerçek çağrı, müşteri veya şirket verisi içermez. Diyaloglar kural
tabanlı ASR gürültüsü, zaman damgaları ve gri alan empati kusurlarıyla
zenginleştirilir.
"""

from __future__ import annotations

import json
import random
import statistics
from collections import Counter
from dataclasses import asdict, dataclass
from pathlib import Path

from empathy_bench.pii_masker import mask_text

V2_DEFECTS: tuple[str, ...] = (
    "missing_empathy",
    "dismissive_tone",
    "empty_reassurance",
    "premature_close",
    "overtalk",
)

DEFECT_LABELS_TR_V2: dict[str, str] = {
    "missing_empathy": "Duygusal zirvede yalnızca prosedür okuma",
    "dismissive_tone": "Kibar görünen küçümseyici ton",
    "empty_reassurance": "Somut adım yerine genel teselli",
    "premature_close": "Son endişe çözülmeden kapatma",
    "overtalk": "Söz kesme ve uzun monolog",
}

FILLERS: tuple[str, ...] = ("eee", "yani", "şey", "hı hı", "işte", "efendim")

SEED_FIELDS: tuple[str, ...] = (
    "seed_id",
    "scenario",
    "domain",
    "issue_summary_tr",
    "customer_emotion",
    "verification_method",
    "customer_opening_tr",
    "customer_verification_tr",
    "customer_detail_tr",
    "customer_concern_tr",
    "customer_followup_tr",
    "customer_closing_tr",
    "agent_open_empathy_tr",
    "agent_open_procedure_tr",
    "agent_check_tr",
    "agent_mid_empathy_tr",
    "agent_mid_fact_tr",
    "agent_resolution_tr",
    "agent_resolution_empathy_tr",
    "agent_followup_tr",
    "agent_followup_empathy_tr",
    "agent_close_empathy_tr",
    "agent_close_tr",
    "overtalk_monologue_tr",
    "dismissive_tr",
    "empty_reassurance_tr",
)

EXPECTED_SEED_COUNT = 12


@dataclass(frozen=True)
class CaseSeed:
    seed_id: str
    scenario: str
    domain: str
    issue_summary_tr: str
    customer_emotion: str
    verification_method: str
    customer_opening_tr: str
    customer_verification_tr: str
    customer_detail_tr: str
    customer_concern_tr: str
    customer_followup_tr: str
    customer_closing_tr: str
    agent_open_empathy_tr: str
    agent_open_procedure_tr: str
    agent_check_tr: str
    agent_mid_empathy_tr: str
    agent_mid_fact_tr: str
    agent_resolution_tr: str
    agent_resolution_empathy_tr: str
    agent_followup_tr: str
    agent_followup_empathy_tr: str
    agent_close_empathy_tr: str
    agent_close_tr: str
    overtalk_monologue_tr: str
    dismissive_tr: str
    empty_reassurance_tr: str


@dataclass(frozen=True)
class RealisticPair:
    pair_id: str
    scenario: str
    domain: str
    seed_id: str
    defect: str
    seed: int
    clean_turns: tuple[dict, ...]
    defect_turns: tuple[dict, ...]


def load_case_seeds(path: str | Path) -> list[CaseSeed]:
    source = Path(path)
    seeds: list[CaseSeed] = []
    for line_number, line in enumerate(source.read_text(encoding="utf-8").splitlines(), start=1):
        if not line.strip():
            continue
        raw = json.loads(line)
        missing = set(SEED_FIELDS) - set(raw)
        if missing:
            raise ValueError(f"Satır {line_number}: eksik alanlar {sorted(missing)}")
        payload = {field: mask_text(str(raw[field])) for field in SEED_FIELDS}
        seeds.append(CaseSeed(**payload))
    if len(seeds) != EXPECTED_SEED_COUNT:
        raise ValueError(
            f"Tam {EXPECTED_SEED_COUNT} vaka tohumu bekleniyordu, {len(seeds)} bulundu"
        )
    seed_ids = [seed.seed_id for seed in seeds]
    if len(seed_ids) != len(set(seed_ids)):
        raise ValueError("Vaka tohumu kimlikleri benzersiz olmalı")
    return seeds


def format_timestamp(seconds: int) -> str:
    minutes, remainder = divmod(max(0, seconds), 60)
    return f"{minutes:02d}:{remainder:02d}"


def _join(*parts: str) -> str:
    return " ".join(part.strip() for part in parts if part and part.strip())


def _turn_specs(seed: CaseSeed) -> list[tuple[str, str | None, str]]:
    return [
        ("customer", None, seed.customer_opening_tr),
        ("agent", seed.agent_open_empathy_tr, seed.agent_open_procedure_tr),
        ("customer", None, seed.customer_verification_tr),
        ("agent", None, seed.agent_check_tr),
        ("customer", None, seed.customer_detail_tr),
        ("agent", seed.agent_mid_empathy_tr, seed.agent_mid_fact_tr),
        ("customer", None, seed.customer_concern_tr),
        ("agent", seed.agent_resolution_empathy_tr, seed.agent_resolution_tr),
        ("customer", None, seed.customer_followup_tr),
        ("agent", seed.agent_followup_empathy_tr, seed.agent_followup_tr),
        ("customer", None, seed.customer_closing_tr),
        ("agent", seed.agent_close_empathy_tr, seed.agent_close_tr),
    ]


def build_base_turns(seed: CaseSeed, *, keep_empathy: bool = True) -> list[dict[str, str]]:
    turns: list[dict[str, str]] = []
    for role, empathy, main in _turn_specs(seed):
        text = _join(empathy or "", main) if keep_empathy else main
        turns.append({"role": role, "text": text})
    return turns


def _interrupt(text: str) -> str:
    words = text.split()
    if len(words) <= 5:
        return text.rstrip(".,!?") + "—"
    cut = max(4, int(len(words) * 0.6))
    return " ".join(words[:cut]).rstrip(".,!?") + "—"


def apply_v2_defect(
    base_turns: list[dict[str, str]],
    seed: CaseSeed,
    defect: str,
    rng: random.Random,
) -> list[dict[str, str]]:
    if defect not in V2_DEFECTS:
        raise ValueError(f"Bilinmeyen v2 kusuru: {defect}")
    turns = [dict(turn) for turn in base_turns]

    if defect == "missing_empathy":
        return build_base_turns(seed, keep_empathy=False)

    if defect in {"dismissive_tone", "empty_reassurance"}:
        turns = build_base_turns(seed, keep_empathy=False)
        target = rng.choice([5, 7])
        phrase = seed.dismissive_tr if defect == "dismissive_tone" else seed.empty_reassurance_tr
        turns[target]["text"] = _join(turns[target]["text"], phrase)
        return turns

    if defect == "premature_close":
        turns = turns[:8]
        turns[7]["text"] = _join(turns[7]["text"], "Başka bir şey var mı? İyi günler.")
        return turns

    if defect == "overtalk":
        target = rng.choice([5, 7])
        customer_index = target - 1
        turns[customer_index]["text"] = _interrupt(turns[customer_index]["text"])
        turns[target]["text"] = _join(
            "Bir dakika, sözünüzü kesiyorum;",
            seed.overtalk_monologue_tr,
            turns[target]["text"],
        )
        next_customer = target + 1
        if next_customer < len(turns) and turns[next_customer]["role"] == "customer":
            turns[next_customer]["text"] = _join(
                "Az önce sözümü kestiniz, neyse...",
                turns[next_customer]["text"],
            )
        return turns

    raise AssertionError(defect)


def apply_asr_noise(text: str, rng: random.Random) -> str:
    if not text:
        return text
    noisy = text
    if rng.random() < 0.6:
        noisy = noisy.replace(",", "")
    if rng.random() < 0.35:
        noisy = noisy.rstrip(".!?…")
    if rng.random() < 0.45:
        noisy = f"{rng.choice(FILLERS)}, {noisy}"
    words = noisy.split()
    if len(words) > 6 and rng.random() < 0.3:
        position = rng.randrange(1, len(words) - 1)
        if words[position].isalpha():
            words.insert(position, words[position])
    noisy = " ".join(words)
    if rng.random() < 0.5 and noisy:
        noisy = noisy[0].lower() + noisy[1:]
    return noisy


def materialize_turns(turns: list[dict[str, str]], call_seed: int) -> tuple[dict, ...]:
    timestamp_rng = random.Random(call_seed)
    seconds = 0
    materialized: list[dict] = []
    for index, turn in enumerate(turns):
        if index:
            seconds += timestamp_rng.randint(5, 14)
        role = turn["role"]
        speaker = "MÜŞTERİ" if role == "customer" else "TEMSİLCİ"
        materialized.append(
            {
                "timestamp": format_timestamp(seconds),
                "speaker": speaker,
                "role": role,
                "text": apply_asr_noise(turn["text"], random.Random(call_seed * 1000 + index)),
            }
        )
    return tuple(materialized)


def build_pairs(seeds: list[CaseSeed], seed: int = 2026) -> list[RealisticPair]:
    if len(seeds) != EXPECTED_SEED_COUNT:
        raise ValueError(f"Tam {EXPECTED_SEED_COUNT} vaka tohumu gerekli")
    pairs: list[RealisticPair] = []
    pair_index = 0
    for seed_index, case_seed in enumerate(seeds):
        base_turns = build_base_turns(case_seed)
        clean_turns = materialize_turns(base_turns, call_seed=2026 + seed_index)
        for defect in V2_DEFECTS:
            pair_seed = seed + pair_index
            defect_base = apply_v2_defect(
                base_turns,
                case_seed,
                defect,
                random.Random(pair_seed),
            )
            defect_turns = materialize_turns(defect_base, call_seed=2026 + seed_index)
            pairs.append(
                RealisticPair(
                    pair_id=f"v2_pair_{pair_index:04d}",
                    scenario=case_seed.scenario,
                    domain=case_seed.domain,
                    seed_id=case_seed.seed_id,
                    defect=defect,
                    seed=pair_seed,
                    clean_turns=clean_turns,
                    defect_turns=defect_turns,
                )
            )
            pair_index += 1
    return pairs


def pair_rows(pairs: list[RealisticPair]) -> list[dict]:
    rows: list[dict] = []
    for pair in pairs:
        for condition, turns in (
            ("clean", pair.clean_turns),
            ("defect", pair.defect_turns),
        ):
            rows.append(
                {
                    "pair_id": pair.pair_id,
                    "scenario": pair.scenario,
                    "domain": pair.domain,
                    "seed_id": pair.seed_id,
                    "defect": pair.defect,
                    "defect_label_tr": DEFECT_LABELS_TR_V2[pair.defect],
                    "defect_strength": "subtle",
                    "condition": condition,
                    "seed": pair.seed,
                    "synthetic": True,
                    "semi_synthetic": True,
                    "label_origin": "kuralli_gri_alan_kusur_enjeksiyonu",
                    "human_validation": False,
                    "valid_for_inference": False,
                    "asr_noise": True,
                    "pii_masked": True,
                    "turns": [dict(turn) for turn in turns],
                }
            )
    return rows


def write_dataset(rows: list[dict], out_path: str | Path) -> Path:
    out = Path(out_path)
    out.parent.mkdir(parents=True, exist_ok=True)
    with out.open("w", encoding="utf-8", newline="\n") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")
    return out


def build_manifest(rows: list[dict], seed: int) -> dict:
    turn_counts = [len(row["turns"]) for row in rows]
    return {
        "version": "gercekci_cagri_ciftleri_v2",
        "created_with": "scripts/generate_realistic_dataset.py",
        "seed": seed,
        "n_pairs": len({row["pair_id"] for row in rows}),
        "n_calls": len(rows),
        "conditions": dict(Counter(row["condition"] for row in rows)),
        "defects": dict(Counter(row["defect"] for row in rows if row["condition"] == "defect")),
        "defect_labels_tr": dict(DEFECT_LABELS_TR_V2),
        "scenarios": dict(Counter(row["scenario"] for row in rows if row["condition"] == "clean")),
        "seed_ids": sorted({row["seed_id"] for row in rows}),
        "dialogue": {
            "min_turns": min(turn_counts),
            "max_turns": max(turn_counts),
            "median_turns": statistics.median(turn_counts),
        },
        "source": {
            "case_seeds": "data/seeds/v2_case_seeds.jsonl",
            "seed_count": len({row["seed_id"] for row in rows}),
            "origin_tr": (
                "Gerçek müşteri şikâyeti örüntülerinden soyutlanarak yazılmış özgün, "
                "PII maskeli yerel vaka tohumları"
            ),
        },
        "pii_masking": {
            "applied": True,
            "placeholders": [
                "[MÜŞTERİ_ADI]",
                "[TCKN]",
                "[TELEFON]",
                "[TUTAR]",
                "[IBAN]",
                "[E_POSTA]",
                "[SON_DORT_HANE]",
            ],
        },
        "asr_noise": {
            "applied": True,
            "types_tr": [
                "dolgu sözcükleri",
                "noktalama eksiltme",
                "büyük/küçük harf bozulması",
                "sözcük tekrarı",
                "devrik ve kesik cümle",
            ],
        },
        "defect_strength": "subtle",
        "synthetic": True,
        "semi_synthetic": True,
        "label_origin": "kuralli_gri_alan_kusur_enjeksiyonu",
        "human_validation": False,
        "valid_for_inference": False,
        "caveat_tr": (
            "Tüm etiketler kural tabanlı gri alan kusur enjeksiyonuna dayanır. "
            "Veri yarı-sentetiktir; gerçek çağrı performansı, insan uzlaşması veya "
            "saha doğrulaması değildir."
        ),
    }


def seed_as_dict(seed: CaseSeed) -> dict:
    return asdict(seed)
