"""OpenCode CLI üzerinden sohbet ve karar modeli çağrıları.

Takip edilebilirlik için tüm çağrılar `opencode api post` komutuyla yapılır.
Komut yolu varsayılan olarak PATH'teki `opencode`dur; farklı bir kurulum için
`--opencode-command` kullanılabilir. Proje hiçbir mutlak makine yolu içermez.
"""

from __future__ import annotations

import json
import subprocess
import time
from dataclasses import dataclass
from typing import Any

DECISIONS_PATH = "/api/experimental/generate/decisions"
TEXT_PATH = "/api/experimental/generate/text"


class OpenCodeCallError(RuntimeError):
    def __init__(
        self,
        message: str,
        *,
        tag: str = "",
        reason: str = "",
        status: int | None = None,
        retry_after_ms: int | None = None,
        raw_stdout: str = "",
        raw_stderr: str = "",
    ) -> None:
        super().__init__(message)
        self.tag = tag
        self.reason = reason
        self.status = status
        self.retry_after_ms = retry_after_ms
        self.raw_stdout = raw_stdout
        self.raw_stderr = raw_stderr


@dataclass
class CallResult:
    data: Any
    latency_s: float
    attempts: int


def _summarize_message(message: str) -> str:
    """Hata mesajından hesap/URL bilgisini ayıklar."""
    trimmed = message.split("http://", 1)[0].split("https://", 1)[0]
    trimmed = " ".join(trimmed.split())
    return trimmed[:240]


def _parse_error(result: subprocess.CompletedProcess[str]) -> OpenCodeCallError:
    stdout = (result.stdout or "").strip()
    stderr = (result.stderr or "").strip()
    payload: dict[str, Any] = {}
    if stdout.startswith("{"):
        try:
            loaded = json.loads(stdout)
            if isinstance(loaded, dict):
                payload = (
                    loaded.get("error", loaded) if isinstance(loaded.get("error"), dict) else loaded
                )
        except json.JSONDecodeError:
            payload = {}
    tag = str(payload.get("_tag", ""))
    reason = str(payload.get("reason", ""))
    status_value = payload.get("status")
    status = int(status_value) if isinstance(status_value, int) else None
    retry_after = payload.get("retryAfterMs")
    retry_after_ms = int(retry_after) if isinstance(retry_after, (int, float)) else None
    message = _summarize_message(str(payload.get("message", stdout or stderr or "bilinmeyen hata")))
    detail = f"{tag}/{reason}" if tag or reason else "hata"
    return OpenCodeCallError(
        f"OpenCode çağrısı başarısız ({detail}, çıkış kodu {result.returncode}): {message}",
        tag=tag,
        reason=reason,
        status=status,
        retry_after_ms=retry_after_ms,
        raw_stdout=stdout[:2000],
        raw_stderr=stderr[:500],
    )


def call_api(
    command: str,
    path: str,
    payload: dict,
    *,
    timeout: int = 240,
) -> CallResult:
    started = time.time()
    try:
        result = subprocess.run(
            [
                command,
                "api",
                "post",
                path,
                "--data",
                json.dumps(payload, ensure_ascii=False),
            ],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=timeout,
            check=False,
        )
    except FileNotFoundError as exc:
        raise OpenCodeCallError(
            f"OpenCode CLI bulunamadı: {command!r}. "
            "PATH'e ekleyin veya --opencode-command kullanın."
        ) from exc
    except subprocess.TimeoutExpired as exc:
        raise OpenCodeCallError(f"OpenCode çağrısı zaman aşımına uğradı ({timeout} sn).") from exc
    latency = round(time.time() - started, 3)
    if result.returncode != 0:
        raise _parse_error(result)
    try:
        data = json.loads(result.stdout)
    except json.JSONDecodeError as exc:
        raise OpenCodeCallError(
            f"OpenCode yanıtı JSON değil: {result.stdout[:200]!r}",
            raw_stdout=(result.stdout or "")[:2000],
            raw_stderr=(result.stderr or "")[:500],
        ) from exc
    return CallResult(data=data, latency_s=latency, attempts=1)


def call_generate_text(
    command: str,
    provider_id: str,
    model_id: str,
    prompt: str,
    *,
    timeout: int = 240,
) -> CallResult:
    payload = {
        "prompt": prompt,
        "model": {"providerID": provider_id, "id": model_id},
    }
    return call_api(command, TEXT_PATH, payload, timeout=timeout)


def call_generate_decisions(
    command: str,
    payload: dict,
    *,
    timeout: int = 240,
) -> CallResult:
    return call_api(command, DECISIONS_PATH, payload, timeout=timeout)


def extract_text(data: Any) -> str:
    if isinstance(data, dict):
        inner = data.get("data", data)
        if isinstance(inner, dict):
            for key in ("text", "content", "output"):
                value = inner.get(key)
                if isinstance(value, str):
                    return value
    raise OpenCodeCallError(f"Metin yanıtı beklenen biçimde değil: {str(data)[:200]}")
