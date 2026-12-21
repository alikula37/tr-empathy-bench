from __future__ import annotations

import json
import re
from collections import Counter
from pathlib import Path

from empathy_bench.pii_masker import find_pii
from empathy_bench.realistic_data import (
    FILLERS,
    V2_DEFECTS,
    build_manifest,
    build_pairs,
    load_case_seeds,
    pair_rows,
)

ROOT = Path(__file__).resolve().parents[1]
SEEDS_PATH = ROOT / "data" / "seeds" / "v2_case_seeds.jsonl"
DATASET_PATH = ROOT / "data" / "gercekci_cagri_ciftleri_v2.jsonl"
TIMESTAMP_RE = re.compile(r"^\d{2}:\d{2}$")


def _rows() -> list[dict]:
    seeds = load_case_seeds(SEEDS_PATH)
    return pair_rows(build_pairs(seeds, seed=2026))


def test_full_factorial_v2() -> None:
    seeds = load_case_seeds(SEEDS_PATH)
    assert len(seeds) == 12
    pairs = build_pairs(seeds, seed=2026)
    assert len(pairs) == 60
    combos = Counter((pair.scenario, pair.defect) for pair in pairs)
    assert len(combos) == 12 * len(V2_DEFECTS)
    assert set(combos.values()) == {1}
    assert {pair.pair_id for pair in pairs} == {f"v2_pair_{index:04d}" for index in range(60)}


def test_rows_flags_and_balance() -> None:
    rows = _rows()
    assert len(rows) == 120
    assert Counter(row["condition"] for row in rows) == {"clean": 60, "defect": 60}
    assert Counter(row["defect"] for row in rows if row["condition"] == "defect") == {
        defect: 12 for defect in V2_DEFECTS
    }
    for row in rows:
        assert row["valid_for_inference"] is False
        assert row["human_validation"] is False
        assert row["synthetic"] is True
        assert row["semi_synthetic"] is True
        assert row["defect_strength"] == "subtle"
        assert row["asr_noise"] is True
        assert row["pii_masked"] is True


def test_turn_structure_timestamps_and_identity_flow() -> None:
    for row in _rows():
        turns = row["turns"]
        assert 8 <= len(turns) <= 12
        seconds: list[int] = []
        for turn in turns:
            assert TIMESTAMP_RE.match(turn["timestamp"])
            minutes, remainder = turn["timestamp"].split(":")
            seconds.append(int(minutes) * 60 + int(remainder))
            expected_speaker = "MÜŞTERİ" if turn["role"] == "customer" else "TEMSİLCİ"
            assert turn["speaker"] == expected_speaker
            assert turn["text"]
        assert seconds == sorted(seconds)
        agent_text = " ".join(turn["text"] for turn in turns if turn["role"] == "agent").lower()
        customer_text = " ".join(turn["text"] for turn in turns if turn["role"] == "customer")
        assert "son dört" in agent_text or "doğrula" in agent_text
        assert any(placeholder in customer_text for placeholder in ("[SON_DORT_HANE]", "[E_POSTA]"))


def test_asr_noise_and_pii_masking() -> None:
    rows = _rows()
    all_text = " ".join(turn["text"] for row in rows for turn in row["turns"]).lower()
    assert any(filler in all_text for filler in FILLERS)
    assert "[tutar]" in all_text
    for row in rows:
        for turn in row["turns"]:
            text = turn["text"]
            counts = find_pii(text)
            assert counts["tckn"] == 0
            assert counts["telefon"] == 0
            assert counts["tutar"] == 0
            assert counts["iban"] == 0
            assert counts["e_posta"] == 0
            assert counts["son_dort_hane"] == 0
            assert "10000000146" not in text


def test_clean_rows_are_identical_within_seed() -> None:
    clean_by_seed: dict[str, list[dict]] = {}
    for row in _rows():
        if row["condition"] != "clean":
            continue
        if row["seed_id"] in clean_by_seed:
            assert row["turns"] == clean_by_seed[row["seed_id"]]
        else:
            clean_by_seed[row["seed_id"]] = row["turns"]
    assert len(clean_by_seed) == 12


def test_defects_are_subtle_and_distinct() -> None:
    seeds = {seed.seed_id: seed for seed in load_case_seeds(SEEDS_PATH)}
    rows = _rows()
    for row in rows:
        if row["condition"] != "defect":
            continue
        seed = seeds[row["seed_id"]]
        agent_text = " ".join(
            turn["text"] for turn in row["turns"] if turn["role"] == "agent"
        ).lower()
        if row["defect"] == "missing_empathy":
            assert "sizi anlıyorum" not in agent_text
            assert "farkındayım" not in agent_text
            assert "merak etmeyin" not in agent_text
        elif row["defect"] == "dismissive_tone":
            token = max(
                re.findall(r"[a-zçğıöşü]+", seed.dismissive_tr.lower()),
                key=len,
            )
            assert token in agent_text
        elif row["defect"] == "empty_reassurance":
            token = max(
                re.findall(r"[a-zçğıöşü]+", seed.empty_reassurance_tr.lower()),
                key=len,
            )
            assert token in agent_text
        elif row["defect"] == "premature_close":
            assert len(row["turns"]) == 8
            last_words = set(
                re.findall(
                    r"[a-zçğıöşü]+",
                    row["turns"][-1]["text"].lower().replace("\u0307", ""),
                )
            )
            assert {"başka", "iyi", "günler"} <= last_words
        elif row["defect"] == "overtalk":
            assert any(
                turn["role"] == "customer" and turn["text"].endswith("—") for turn in row["turns"]
            )
            assert "sözünüzü kesiyorum" in agent_text
            assert any(
                turn["role"] == "customer" and "sözümü kestiniz" in turn["text"]
                for turn in row["turns"]
            )
            assert max(len(turn["text"]) for turn in row["turns"] if turn["role"] == "agent") > 250


def test_generation_is_deterministic_and_manifest() -> None:
    rows = _rows()
    assert rows == _rows()
    manifest = build_manifest(rows, seed=2026)
    assert manifest["n_pairs"] == 60
    assert manifest["n_calls"] == 120
    assert manifest["defects"] == {defect: 12 for defect in V2_DEFECTS}
    assert manifest["dialogue"]["min_turns"] == 8
    assert manifest["dialogue"]["max_turns"] == 12
    assert manifest["valid_for_inference"] is False
    assert manifest["human_validation"] is False
    assert manifest["semi_synthetic"] is True
    assert manifest["source"]["seed_count"] == 12
    serialized = json.dumps(manifest, ensure_ascii=False).lower()
    assert "huggingface" not in serialized


def test_checked_in_dataset_matches_generator() -> None:
    checked_in = [
        json.loads(line)
        for line in DATASET_PATH.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    assert checked_in == _rows()
