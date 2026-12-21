"""Deterministik kişisel veri maskeleme yardımcıları.

Bu modül, yarı-sentetik çağrı metinlerinden kişisel veri görünümlü ifadeleri
sabırlı ve tekrarlanabilir biçimde maskeler. Girdi metni değiştirilmez; yeni bir
metin döndürülür. Maskeleme idempotenttir: aynı metne iki kez uygulandığında
sonuç değişmez.
"""

from __future__ import annotations

import re

PLACEHOLDER_CUSTOMER_NAME = "[MÜŞTERİ_ADI]"
PLACEHOLDER_TCKN = "[TCKN]"
PLACEHOLDER_PHONE = "[TELEFON]"
PLACEHOLDER_AMOUNT = "[TUTAR]"
PLACEHOLDER_IBAN = "[IBAN]"
PLACEHOLDER_EMAIL = "[E_POSTA]"
PLACEHOLDER_LAST_FOUR = "[SON_DORT_HANE]"

_KNOWN_FIRST_NAMES: tuple[str, ...] = (
    "Ahmet",
    "Ali",
    "Ayşe",
    "Emine",
    "Elif",
    "Fatma",
    "Hatice",
    "Hüseyin",
    "Mehmet",
    "Merve",
    "Murat",
    "Mustafa",
    "Özlem",
    "Yusuf",
    "Zeynep",
)

_KNOWN_NAMES_RE = re.compile(r"\b(" + "|".join(_KNOWN_FIRST_NAMES) + r")\b")

_EMAIL_RE = re.compile(
    r"\b[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}\b",
    re.IGNORECASE,
)
_IBAN_RE = re.compile(
    r"(?<!\w)TR\d{2}[ \t]?(?:\d{4}[ \t]?){5}\d{2}(?!\w)",
    re.IGNORECASE,
)
_PHONE_RE = re.compile(
    r"(?<!\d)(?:\+?90[\s\-]?)?(?:0[\s\-]?)?\(?[2-5]\d{2}\)?[\s\-]?\d{3}[\s\-]?\d{2}[\s\-]?\d{2}(?!\d)"
)
_TCKN_RE = re.compile(r"(?<!\d)\d{11}(?!\d)")
_AMOUNT_RE = re.compile(
    r"(?<![\w])(?:₺[ \t]*)?\d{1,3}(?:[.\s]\d{3})*(?:,\d{1,2})?[ \t]*(?:TL|₺|lira|Lira|TRY)(?![\w])"
)
_LAST_FOUR_RE = re.compile(
    r"(?i)\b(son[ \t]+(?:dört|4)[ \t]+hane(?:si|sini)?)[ \t]*[:=]?[ \t]*\d{4}\b"
)
_HONORIFIC_BEFORE_RE = re.compile(
    r"\b(?:Sayın|Bay|Bayan)[ \t]+[A-ZÇĞİÖŞÜ][a-zçğıöşü]+(?:[ \t]+[A-ZÇĞİÖŞÜ][a-zçğıöşü]+)?\b"
)
_HONORIFIC_AFTER_RE = re.compile(
    r"\b[A-ZÇĞİÖŞÜ][a-zçğıöşü]+(?:[ \t]+[A-ZÇĞİÖŞÜ][a-zçğıöşü]+)?[ \t]+"
    r"(?:Hanım|Bey|Beyefendi|Hanımefendi|Beyim)\b"
)
_NAME_CONTEXT_RE = re.compile(
    r"\b(adım|adı|ismim|ismi|adım[ \t]+soyadım)[ \t]+"
    r"([A-ZÇĞİÖŞÜa-zçğıöşü]+(?:[ \t]+[A-ZÇĞİÖŞÜa-zçğıöşü]+)?)"
)


def _is_known_name(candidate: str) -> bool:
    first = candidate.split()[0] if candidate.split() else ""
    return first in _KNOWN_FIRST_NAMES or (bool(first) and first[0].isupper())


def _mask_name_context(match: re.Match[str]) -> str:
    prefix = match.group(1)
    candidate = match.group(2)
    if not _is_known_name(candidate):
        return match.group(0)
    return f"{prefix} {PLACEHOLDER_CUSTOMER_NAME}"


def mask_text(text: str) -> str:
    """Metindeki kişisel veri görünümlü ifadeleri deterministik olarak maskeler."""
    if not text:
        return text
    masked = _EMAIL_RE.sub(PLACEHOLDER_EMAIL, text)
    masked = _IBAN_RE.sub(PLACEHOLDER_IBAN, masked)
    masked = _PHONE_RE.sub(PLACEHOLDER_PHONE, masked)
    masked = _TCKN_RE.sub(PLACEHOLDER_TCKN, masked)
    masked = _AMOUNT_RE.sub(PLACEHOLDER_AMOUNT, masked)
    masked = _LAST_FOUR_RE.sub(rf"\1 {PLACEHOLDER_LAST_FOUR}", masked)
    masked = _HONORIFIC_BEFORE_RE.sub(PLACEHOLDER_CUSTOMER_NAME, masked)
    masked = _HONORIFIC_AFTER_RE.sub(PLACEHOLDER_CUSTOMER_NAME, masked)
    masked = _NAME_CONTEXT_RE.sub(_mask_name_context, masked)
    masked = _KNOWN_NAMES_RE.sub(PLACEHOLDER_CUSTOMER_NAME, masked)
    return masked


def mask_record(value: object) -> object:
    """İç içe sözlük/liste yapısındaki tüm metinleri maskeler."""
    if isinstance(value, str):
        return mask_text(value)
    if isinstance(value, list):
        return [mask_record(item) for item in value]
    if isinstance(value, tuple):
        return tuple(mask_record(item) for item in value)
    if isinstance(value, dict):
        return {key: mask_record(item) for key, item in value.items()}
    return value


def find_pii(text: str) -> dict[str, int]:
    """Maskeleme öncesi kaba kişisel veri sayımı döndürür."""
    return {
        "musteri_adi": len(_KNOWN_NAMES_RE.findall(text))
        + len(_HONORIFIC_BEFORE_RE.findall(text))
        + len(_HONORIFIC_AFTER_RE.findall(text)),
        "tckn": len(_TCKN_RE.findall(text)),
        "telefon": len(_PHONE_RE.findall(text)),
        "tutar": len(_AMOUNT_RE.findall(text)),
        "iban": len(_IBAN_RE.findall(text)),
        "e_posta": len(_EMAIL_RE.findall(text)),
        "son_dort_hane": len(_LAST_FOUR_RE.findall(text)),
    }
