from __future__ import annotations

from empathy_bench.pii_masker import find_pii, mask_record, mask_text


def test_masks_core_pii_types() -> None:
    raw = (
        "Ayşe Hanım, TCKN 10000000146, telefon 0532 123 45 67, "
        "faturam 4.000 TL, IBAN TR33 0006 1005 1978 6457 8413 26, "
        "e-posta ayse@example.com, adım Mehmet, son dört hane 4821."
    )
    masked = mask_text(raw)
    assert "[MÜŞTERİ_ADI]" in masked
    assert "[TCKN]" in masked
    assert "[TELEFON]" in masked
    assert "[TUTAR]" in masked
    assert "[IBAN]" in masked
    assert "[E_POSTA]" in masked
    assert "[SON_DORT_HANE]" in masked
    for secret in (
        "10000000146",
        "0532 123 45 67",
        "4.000 TL",
        "TR33",
        "ayse@example.com",
        "Mehmet",
        "4821",
    ):
        assert secret not in masked


def test_mask_is_idempotent_and_preserves_timestamps() -> None:
    raw = "[00:12] MÜŞTERİ: Adım Ayşe, kartımdan 1.250,50 TL çekilmiş."
    once = mask_text(raw)
    twice = mask_text(once)
    assert once == twice
    assert once.startswith("[00:12] MÜŞTERİ:")
    assert "[MÜŞTERİ_ADI]" in once
    assert "[TUTAR]" in once
    assert mask_text("[TUTAR] ve [TCKN] zaten maskeli.") == "[TUTAR] ve [TCKN] zaten maskeli."


def test_find_pii_counts_and_empty_input() -> None:
    raw = "TCKN 10000000146, telefon 0532 123 45 67, tutar 250 TL, adım Zeynep."
    counts = find_pii(raw)
    assert counts["tckn"] == 1
    assert counts["telefon"] == 1
    assert counts["tutar"] == 1
    assert counts["musteri_adi"] >= 1
    assert mask_text("") == ""
    assert find_pii("")["tckn"] == 0


def test_mask_record_recurses() -> None:
    record = {"text": "telefon 0532 123 45 67", "turns": [{"text": "tutar 250 TL"}]}
    masked = mask_record(record)
    assert masked["text"] == "telefon [TELEFON]"
    assert masked["turns"][0]["text"] == "tutar [TUTAR]"
