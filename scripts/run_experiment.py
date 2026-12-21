"""EAS-T puanlamasını OpenCode modelleriyle çalıştırır."""

from __future__ import annotations

import argparse
import json
import sys
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from empathy_bench.clients import (  # noqa: E402
    OpenCodeCallError,
    call_generate_decisions,
    call_generate_text,
    extract_text,
)
from empathy_bench.eas import EasRubric, compute_scores, load_rubric  # noqa: E402
from empathy_bench.prompt import (  # noqa: E402
    build_chat_batch_prompt,
    build_chat_prompt,
    build_decision_payload,
    format_transcript,
)
from empathy_bench.scoring import (  # noqa: E402
    parse_chat_batch_response,
    parse_chat_response,
    parse_decision_response,
)


def now_iso() -> str:
    return datetime.now(UTC).replace(microsecond=0).isoformat()


def _repo_relative(path: Path) -> str:
    try:
        return path.resolve().relative_to(ROOT.resolve()).as_posix()
    except ValueError:
        return path.name


def load_jsonl(path: Path) -> list[dict]:
    if not path.exists():
        return []
    return [
        json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()
    ]


def write_jsonl(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        for row in rows:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")


def resolve_model_keys(config: dict, specification: str) -> list[str]:
    if specification == "requested":
        keys = list(config["requested"])
    elif specification == "fallbacks":
        keys = list(config["fallbacks"])
    elif specification == "all":
        keys = [model["key"] for model in config["models"]]
    elif specification == "accessible":
        keys = list(config["requested"]) + list(config["fallbacks"])
    else:
        keys = [part.strip() for part in specification.split(",") if part.strip()]
    known = {model["key"] for model in config["models"]}
    unknown = set(keys) - known
    if unknown:
        raise SystemExit(f"Bilinmeyen model anahtarları: {sorted(unknown)}")
    if not keys:
        raise SystemExit("En az bir model seçilmeli")
    return keys


def error_status(exc: Exception, completed: int, total: int) -> dict[str, str]:
    if isinstance(exc, OpenCodeCallError):
        code_parts = []
        if exc.status is not None:
            code_parts.append(f"http_{exc.status}")
        if exc.reason:
            code_parts.append(exc.reason)
        if exc.tag and not code_parts:
            code_parts.append(exc.tag)
        code = "_".join(code_parts) or "opencode_error"
        if exc.reason == "rate_limit" or exc.status in {402, 429}:
            note = "Kota veya kullanım sınırı nedeniyle çağrı çalıştırılamadı."
            status = "unavailable"
        elif exc.tag == "UnsupportedModelError":
            note = "Model bu API türünü desteklemiyor."
            status = "unavailable"
        elif exc.tag == "ModelNotFoundError" or exc.reason == "invalid_request":
            note = "Sağlayıcı modeli bu hesapla kullanıma açmadı veya isteği reddetti."
            status = "unavailable"
        elif "zaman aşımı" in str(exc):
            note = "Çağrı zaman aşımına uğradı."
            status = "error"
        else:
            note = "Sağlayıcı çağrısı tamamlanamadı."
            status = "error"
        if completed > 0 and status != "unavailable":
            status = "partial"
        return {"status": status, "reason_code": code, "note_tr": note}
    if isinstance(exc, ValueError):
        return {
            "status": "error" if completed == 0 else "partial",
            "reason_code": "parse_error",
            "note_tr": "Model yanıtı beklenen EAS-T JSON biçimine çözümlenemedi.",
        }
    return {
        "status": "error" if completed == 0 else "partial",
        "reason_code": "unexpected_error",
        "note_tr": "Beklenmeyen bir hata oluştu.",
    }


def is_fatal_provider_error(exc: OpenCodeCallError) -> bool:
    return exc.reason == "rate_limit" or exc.status in {402, 429}


def call_chat_with_retries(
    *,
    command: str,
    model: dict,
    prompt: str,
    timeout: int,
    parse_retries: int,
) -> tuple[dict[str, Any], float, int, dict[str, Any]]:
    last_error: Exception | None = None
    attempts = 1 + max(0, parse_retries)
    for attempt in range(1, attempts + 1):
        current_prompt = prompt
        if last_error is not None:
            current_prompt += (
                "\n\nUYARI: Önceki yanıt geçersizdi ("
                + str(last_error)[:180]
                + "). Yalnızca geçerli JSON döndür; kod bloğu veya açıklama ekleme."
            )
        try:
            result = call_generate_text(
                command,
                model["provider_id"],
                model["model_id"],
                current_prompt,
                timeout=timeout,
            )
            text = extract_text(result.data)
        except OpenCodeCallError as exc:
            if is_fatal_provider_error(exc):
                raise
            last_error = exc
            if attempt >= attempts:
                raise
            continue
        try:
            parsed = parse_chat_response(text)
        except ValueError as exc:
            last_error = exc
            if attempt >= attempts:
                raise
            continue
        raw_record = {"response_text": text, "attempts": attempt}
        return parsed, result.latency_s, attempt, raw_record
    raise last_error if last_error is not None else AssertionError("ulaşılamaz")


def call_chat_batch_with_retries(
    *,
    command: str,
    rubric: EasRubric,
    cases: list[tuple[str, str]],
    model: dict,
    timeout: int,
    parse_retries: int,
) -> tuple[dict[str, dict[str, float]], float, int, dict[str, Any]]:
    prompt = build_chat_batch_prompt(rubric, cases)
    task_ids = [task_id for task_id, _ in cases]
    last_error: Exception | None = None
    attempts = 1 + max(0, parse_retries)
    for attempt in range(1, attempts + 1):
        current_prompt = prompt
        if last_error is not None:
            current_prompt += (
                "\n\nUYARI: Önceki yanıt geçersizdi ("
                + str(last_error)[:180]
                + "). Yalnızca geçerli JSON döndür; tüm görüşme kimliklerini eksiksiz ver."
            )
        try:
            result = call_generate_text(
                command,
                model["provider_id"],
                model["model_id"],
                current_prompt,
                timeout=timeout,
            )
            text = extract_text(result.data)
        except OpenCodeCallError as exc:
            if is_fatal_provider_error(exc):
                raise
            last_error = exc
            if attempt >= attempts:
                raise
            continue
        try:
            parsed = parse_chat_batch_response(text, task_ids)
        except ValueError as exc:
            last_error = exc
            if attempt >= attempts:
                raise
            continue
        raw_record = {
            "task_ids": task_ids,
            "response_text": text,
            "attempts": attempt,
        }
        return parsed, result.latency_s, attempt, raw_record
    raise last_error if last_error is not None else AssertionError("ulaşılamaz")


def call_decisions_with_retries(
    *,
    command: str,
    rubric: EasRubric,
    transcript: str,
    model: dict,
    timeout: int,
    parse_retries: int,
) -> tuple[dict[str, Any], float, int, dict[str, Any]]:
    payload = build_decision_payload(
        rubric,
        transcript,
        provider_id=model["provider_id"],
        model_id=model["model_id"],
    )
    attempts = 1 + max(0, parse_retries)
    last_error: Exception | None = None
    for attempt in range(1, attempts + 1):
        try:
            result = call_generate_decisions(command, payload, timeout=timeout)
            parsed = parse_decision_response(result.data)
        except OpenCodeCallError as exc:
            if is_fatal_provider_error(exc):
                raise
            last_error = exc
            if attempt >= attempts:
                raise
            continue
        except ValueError as exc:
            last_error = exc
            if attempt >= attempts:
                raise
            continue
        raw_record = {"response": result.data, "attempts": attempt}
        return parsed, result.latency_s, attempt, raw_record
    raise last_error if last_error is not None else AssertionError("ulaşılamaz")


def build_row(
    *,
    task: dict,
    model: dict,
    model_key: str,
    parsed: dict[str, Any],
    latency_s: float,
    attempts: int,
    batch_size: int = 1,
    batch_latency_s: float | None = None,
) -> dict:
    scores = compute_scores(parsed["item_scores"])
    return {
        "task_id": task["task_id"],
        "pair_id": task["pair_id"],
        "condition": task["condition"],
        "scenario": task["scenario"],
        "domain": task["domain"],
        "defect": task["defect"],
        "defect_label_tr": task["defect_label_tr"],
        "model_key": model_key,
        "model_label": model["label"],
        "model": f"opencode:{model['provider_id']}/{model['model_id']}",
        "provider_id": model["provider_id"],
        "model_id": model["model_id"],
        "api": model["api"],
        "role": model["role"],
        "repeat": 0,
        "item_scores": scores["item_scores"],
        "subscales": scores["subscales"],
        "total": scores["total"],
        "normalized_100": scores["normalized_100"],
        "mean_confidence": parsed.get("mean_confidence"),
        "latency_s": latency_s,
        "attempts": attempts,
        "batch_size": batch_size,
        "batch_latency_s": batch_latency_s,
        "valid_for_inference": False,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--dataset",
        type=Path,
        default=ROOT / "data" / "sentetik_cagri_ciftleri_v1.jsonl",
    )
    parser.add_argument(
        "--rubric",
        type=Path,
        default=ROOT / "rubrics" / "eas_t_transcript_v1.json",
    )
    parser.add_argument(
        "--config",
        type=Path,
        default=ROOT / "configs" / "models.json",
    )
    parser.add_argument(
        "--models",
        default="requested",
        help="requested | fallbacks | all | accessible | virgülle ayrılmış model anahtarları",
    )
    parser.add_argument("--opencode-command", default="opencode")
    parser.add_argument(
        "--out-rows",
        type=Path,
        default=ROOT / "docs" / "results" / "satir_duzeyi_v0.1.0.jsonl",
    )
    parser.add_argument(
        "--out-raw-dir",
        type=Path,
        default=ROOT / "docs" / "results" / "raw",
    )
    parser.add_argument(
        "--out-status",
        type=Path,
        default=ROOT / "docs" / "results" / "model_durumu_v0.1.0.json",
    )
    parser.add_argument(
        "--status-version",
        default="model_durumu_v1",
        help="Durum dosyasının sürüm etiketi (v2 için model_durumu_v2).",
    )
    parser.add_argument("--timeout", type=int, default=600)
    parser.add_argument("--parse-retries", type=int, default=1)
    parser.add_argument("--chat-batch-size", type=int, default=8)
    parser.add_argument("--limit", type=int, default=0)
    parser.add_argument(
        "--probe",
        action="store_true",
        help="Yalnızca ilk görevi dene, satır yazma; model erişim durumunu kaydet.",
    )
    args = parser.parse_args()

    config = json.loads(args.config.read_text(encoding="utf-8"))
    model_map = {model["key"]: model for model in config["models"]}
    selected_keys = resolve_model_keys(config, args.models)
    rubric = load_rubric(args.rubric)
    dataset = load_jsonl(args.dataset)
    if not dataset:
        raise SystemExit(f"Veri kümesi boş: {args.dataset}")
    tasks = [
        {
            "task_id": f"{row['pair_id']}_{row['condition']}",
            "pair_id": row["pair_id"],
            "condition": row["condition"],
            "scenario": row["scenario"],
            "domain": row["domain"],
            "defect": row["defect"],
            "defect_label_tr": row.get("defect_label_tr", ""),
            "transcript": format_transcript(row["turns"]),
        }
        for row in dataset
    ]
    if args.limit > 0:
        tasks = tasks[: args.limit]

    existing_rows = load_jsonl(args.out_rows)
    rows_by_other = [row for row in existing_rows if row["model_key"] not in selected_keys]
    rows_by_model: dict[str, list[dict]] = {
        key: [row for row in existing_rows if row["model_key"] == key] for key in selected_keys
    }

    existing_status: dict[str, Any] = {}
    if args.out_status.exists():
        loaded_status = json.loads(args.out_status.read_text(encoding="utf-8"))
        if isinstance(loaded_status.get("models"), dict):
            existing_status = loaded_status["models"]

    def checkpoint() -> None:
        combined = rows_by_other + [row for key in selected_keys for row in rows_by_model[key]]
        write_jsonl(args.out_rows, combined)

    args.out_raw_dir.mkdir(parents=True, exist_ok=True)
    for model_key in selected_keys:
        model = model_map[model_key]
        started_at = now_iso()
        raw_path = args.out_raw_dir / f"{model_key}.jsonl"
        done_ids = {row["task_id"] for row in rows_by_model[model_key]}
        pending_tasks = [task for task in tasks if task["task_id"] not in done_ids]
        completed = len(rows_by_model[model_key])
        resumed = completed > 0
        status_entry: dict[str, Any] = {
            **model,
            "selected_in_run": True,
            "status": "running",
            "reason_code": "",
            "note_tr": "",
            "completed_tasks": completed,
            "total_tasks": len(tasks),
            "started_at": started_at,
            "finished_at": "",
            "valid_for_inference": False,
            "resumed": resumed,
        }
        try:
            if args.probe:
                probe_task = tasks[0]
                if model["api"] == "decisions":
                    call_decisions_with_retries(
                        command=args.opencode_command,
                        rubric=rubric,
                        transcript=probe_task["transcript"],
                        model=model,
                        timeout=args.timeout,
                        parse_retries=0,
                    )
                else:
                    call_chat_with_retries(
                        command=args.opencode_command,
                        model=model,
                        prompt=build_chat_prompt(rubric, probe_task["transcript"]),
                        timeout=args.timeout,
                        parse_retries=0,
                    )
                status_entry.update(
                    {
                        "status": "available",
                        "reason_code": "",
                        "note_tr": (
                            "Model ilk deneme çağrısına yanıt verdi; "
                            "tam çalıştırma ayrıca yapılmalıdır."
                        ),
                        "completed_tasks": 0,
                    }
                )
                print(f"[{model_key}] DENEME: erişilebilir", flush=True)
            elif not pending_tasks:
                status_entry.update(
                    {
                        "status": "completed",
                        "reason_code": "",
                        "note_tr": "",
                    }
                )
                print(
                    f"[{model_key}] atlandı: {completed}/{len(tasks)} zaten tamamlanmış", flush=True
                )
            else:
                with raw_path.open("a", encoding="utf-8", newline="\n") as raw_handle:
                    if model["api"] == "text" and args.chat_batch_size > 1:
                        chunk_size = args.chat_batch_size
                    else:
                        chunk_size = 1
                    for chunk_start in range(0, len(pending_tasks), chunk_size):
                        chunk = pending_tasks[chunk_start : chunk_start + chunk_size]
                        chunk_results: list[tuple[dict, dict, float, int, int, float | None]] = []
                        raw_records: list[dict] = []
                        if model["api"] == "decisions":
                            for task in chunk:
                                parsed, latency_s, attempts, raw_record = (
                                    call_decisions_with_retries(
                                        command=args.opencode_command,
                                        rubric=rubric,
                                        transcript=task["transcript"],
                                        model=model,
                                        timeout=args.timeout,
                                        parse_retries=args.parse_retries,
                                    )
                                )
                                chunk_results.append(
                                    (task, parsed, latency_s, attempts, 1, latency_s)
                                )
                                raw_records.append(
                                    {
                                        "task_id": task["task_id"],
                                        "model_key": model_key,
                                        "attempts": attempts,
                                        **raw_record,
                                    }
                                )
                        elif model["api"] == "text" and len(chunk) > 1:
                            try:
                                parsed_map, batch_latency, attempts, raw_record = (
                                    call_chat_batch_with_retries(
                                        command=args.opencode_command,
                                        rubric=rubric,
                                        cases=[
                                            (task["task_id"], task["transcript"]) for task in chunk
                                        ],
                                        model=model,
                                        timeout=args.timeout,
                                        parse_retries=args.parse_retries,
                                    )
                                )
                                per_task_latency = round(batch_latency / len(chunk), 3)
                                for task in chunk:
                                    parsed = {
                                        "item_scores": parsed_map[task["task_id"]],
                                        "mean_confidence": None,
                                    }
                                    chunk_results.append(
                                        (
                                            task,
                                            parsed,
                                            per_task_latency,
                                            attempts,
                                            len(chunk),
                                            batch_latency,
                                        )
                                    )
                                raw_records.append(
                                    {
                                        "model_key": model_key,
                                        "attempts": attempts,
                                        **raw_record,
                                    }
                                )
                            except ValueError:
                                # Toplu yanıt çözümlenemedi: bu paketi tek tek dene.
                                for task in chunk:
                                    prompt = build_chat_prompt(rubric, task["transcript"])
                                    parsed, latency_s, attempts, raw_record = (
                                        call_chat_with_retries(
                                            command=args.opencode_command,
                                            model=model,
                                            prompt=prompt,
                                            timeout=args.timeout,
                                            parse_retries=args.parse_retries,
                                        )
                                    )
                                    chunk_results.append(
                                        (task, parsed, latency_s, attempts, 1, latency_s)
                                    )
                                    raw_records.append(
                                        {
                                            "task_id": task["task_id"],
                                            "model_key": model_key,
                                            "attempts": attempts,
                                            **raw_record,
                                        }
                                    )
                        elif model["api"] == "text":
                            task = chunk[0]
                            prompt = build_chat_prompt(rubric, task["transcript"])
                            parsed, latency_s, attempts, raw_record = call_chat_with_retries(
                                command=args.opencode_command,
                                model=model,
                                prompt=prompt,
                                timeout=args.timeout,
                                parse_retries=args.parse_retries,
                            )
                            chunk_results.append((task, parsed, latency_s, attempts, 1, latency_s))
                            raw_records.append(
                                {
                                    "task_id": task["task_id"],
                                    "model_key": model_key,
                                    "attempts": attempts,
                                    **raw_record,
                                }
                            )
                        else:
                            raise ValueError(f"Bilinmeyen API türü: {model['api']}")

                        for (
                            task,
                            parsed,
                            latency_s,
                            attempts,
                            batch_size,
                            batch_latency,
                        ) in chunk_results:
                            row = build_row(
                                task=task,
                                model=model,
                                model_key=model_key,
                                parsed=parsed,
                                latency_s=latency_s,
                                attempts=attempts,
                                batch_size=batch_size,
                                batch_latency_s=batch_latency,
                            )
                            rows_by_model[model_key].append(row)
                            completed += 1
                        for record in raw_records:
                            record.setdefault("valid_for_inference", False)
                            raw_handle.write(json.dumps(record, ensure_ascii=False) + "\n")
                        raw_handle.flush()
                        checkpoint()
                        print(
                            f"[{model_key}] {completed}/{len(tasks)} tamamlandı",
                            flush=True,
                        )
                status_entry.update(
                    {
                        "status": "completed",
                        "reason_code": "",
                        "note_tr": "",
                        "completed_tasks": completed,
                    }
                )
                print(f"[{model_key}] tamamlandı: {completed}/{len(tasks)}", flush=True)
        except Exception as exc:  # noqa: BLE001
            failure = error_status(exc, completed, len(tasks))
            status_entry.update(failure)
            status_entry["completed_tasks"] = completed
            print(
                f"[{model_key}] DURDU: {failure['status']} "
                f"({failure['reason_code']}) - {completed}/{len(tasks)}",
                flush=True,
            )
            if not args.probe:
                checkpoint()

        status_entry["finished_at"] = now_iso()
        existing_status[model_key] = status_entry
        if raw_path.exists() and raw_path.stat().st_size == 0:
            raw_path.unlink()

    status_payload = {
        "version": args.status_version,
        "generated_at": datetime.now(UTC).replace(microsecond=0).isoformat(),
        "valid_for_inference": False,
        "dataset": _repo_relative(args.dataset),
        "rubric": _repo_relative(args.rubric),
        "requested": config["requested"],
        "fallbacks": config["fallbacks"],
        "note_tr": (
            "Durum kaydı yalnızca çağrı erişimini ve çalıştırma sonucunu belgeler; "
            "güncel durum her modelin kendi status ve tamamlanan görev alanlarında gösterilir."
        ),
        "models": existing_status,
    }
    args.out_status.write_text(
        json.dumps(status_payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
        newline="\n",
    )
    print(f"Satırlar: {args.out_rows}", flush=True)
    print(f"Durum: {args.out_status}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
