#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
無人值守：檢查「台北今天起 N 天」是否已有產出，缺的才產生。

預設 N=7（含今天），上班跑一次可預先備好週末／休假日內容。
官網支援未來日排程；YouTube／Facebook 預產日也可上傳（排程該日 00:00 台北公開）。
Gmail／Instagram／Threads 預設仍偏「今天」；Facebook 走排程公開。

用法：
  python run_daily_auto.py                      # 從今天起 7 天，缺才產
  python run_daily_auto.py --days 7
  python run_daily_auto.py --start 20261110      # 從指定日起 7 天
  python run_daily_auto.py --start 20261110 --days 14
  python run_daily_auto.py --force              # 視窗內全部重跑
  python run_daily_auto.py 20261106             # 只處理單一日期

建議：.\\install_daily_task.ps1 掛排程（例如每週一、或每天），電腦開機即可補齊缺口。
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import traceback
from datetime import date, datetime, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

try:
    from dotenv import load_dotenv
except ImportError:

    def load_dotenv(*args, **kwargs):
        return False


TAIPEI = ZoneInfo("Asia/Taipei")
LOG_DIR = ROOT / "logs"
DEFAULT_DAYS = 7


def _today_key() -> str:
    return datetime.now(TAIPEI).strftime("%Y%m%d")


def _today_date():
    return datetime.now(TAIPEI).date()


def _parse_ymd(value: str) -> date:
    raw = (value or "").strip().replace("/", "").replace("-", "")
    if len(raw) != 8 or not raw.isdigit():
        raise ValueError("日期格式請用 YYYYMMDD，例如 20261110")
    return datetime.strptime(raw, "%Y%m%d").date()


def _date_keys(start: date, days: int):
    """Inclusive window: start .. start+(days-1)."""
    days = max(1, int(days))
    for i in range(days):
        d = start + timedelta(days=i)
        yield d.strftime("%Y%m%d")


def _already_generated(yyyymmdd: str) -> bool:
    base = ROOT / yyyymmdd
    gif = base / "gif" / f"daily_{yyyymmdd}.gif"
    mp4 = base / "short" / f"daily_{yyyymmdd}.mp4"
    return gif.exists() or mp4.exists()


def _log_path(tag: str) -> Path:
    LOG_DIR.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(TAIPEI).strftime("%Y%m%d_%H%M%S")
    return LOG_DIR / f"auto_{tag}_{stamp}.log"


def _append_log(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(text)
        if not text.endswith("\n"):
            f.write("\n")


def _maybe_publish_meta(yyyymmdd: str, *, is_today: bool):
    """
    AUTO_PUBLISH_META=facebook,instagram,threads（可選；未設則略過）。
    - facebook：預產日也可發（內容日 00:00 台北排程公開）
    - instagram／threads：僅「今天」立刻發（API 排程支援較窄）
    """
    raw = (os.getenv("AUTO_PUBLISH_META") or "").strip()
    if not raw or raw.lower() in ("0", "false", "no", "off"):
        return None
    channels = [c.strip().lower() for c in raw.replace(";", ",").split(",") if c.strip()]
    channels = [c for c in channels if c in ("facebook", "instagram", "threads")]
    if not is_today:
        channels = [c for c in channels if c == "facebook"]
    if not channels:
        return {"ok": True, "skipped": True, "message": "此日無須發 Meta（非今天且未含 facebook）"}
    from engine.publishers.social_meta import publish_social_channels

    return publish_social_channels(yyyymmdd, channels, ensure_media=True)


def _generate_one(yyyymmdd: str, *, is_today: bool, force: bool, log_file: Path) -> dict:
    """
    產生單日。
    未來日：上官網排程＋YouTube／Facebook 排程公開；關閉 Gmail。
    """
    saved = {
        "GMAIL_DISABLE": os.environ.get("GMAIL_DISABLE"),
    }
    try:
        if not is_today:
            # 未來日：不寄信；社群交給排程公開
            os.environ["GMAIL_DISABLE"] = "true"

        from engine.pipeline import generate_daily

        result = generate_daily(yyyymmdd, force=force)
        summary = {
            "ok": result.get("ok"),
            "date": result.get("date"),
            "isToday": is_today,
            "dir": result.get("dir"),
            "gif": (result.get("files") or {}).get("gif"),
            "shortMp4": (result.get("files") or {}).get("shortMp4"),
            "mail": result.get("mail"),
            "sitePublish": result.get("sitePublish"),
            "youtubePublish": result.get("youtubePublish"),
        }

        try:
            meta = _maybe_publish_meta(yyyymmdd, is_today=is_today)
            if meta is not None:
                summary["meta"] = meta
        except Exception:
            summary["meta"] = {"ok": False, "error": traceback.format_exc()}

        return summary
    finally:
        for k, v in saved.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v


def main(argv=None) -> int:
    load_dotenv(ROOT / ".env", override=True)
    parser = argparse.ArgumentParser(description="名序每日剪紙 － 自動補齊 N 天視窗")
    parser.add_argument(
        "date",
        nargs="?",
        default=None,
        help="單一 YYYYMMDD；省略＝從 --start（或今天）起算 --days 視窗",
    )
    parser.add_argument(
        "--start",
        default=None,
        help="視窗起始日 YYYYMMDD（預設＝台北今天）；不可與位置參數單一日期同時用",
    )
    parser.add_argument(
        "--days",
        type=int,
        default=DEFAULT_DAYS,
        help=f"從起始日起檢查幾天（預設 {DEFAULT_DAYS}）",
    )
    parser.add_argument("--force", action="store_true", help="視窗內已有產出也強制重跑")
    args = parser.parse_args(argv)

    today = _today_key()
    single = (args.date or "").strip().replace("/", "").replace("-", "")
    if single and args.start:
        print("請擇一：單一日期 或 --start，不要同時指定", file=sys.stderr)
        return 2
    if single:
        try:
            _parse_ymd(single)
        except ValueError as e:
            print(str(e), file=sys.stderr)
            return 2
        keys = [single]
        tag = single
    else:
        try:
            start = _parse_ymd(args.start) if args.start else _today_date()
        except ValueError as e:
            print(str(e), file=sys.stderr)
            return 2
        keys = list(_date_keys(start, args.days))
        tag = f"from{keys[0]}_{args.days}d"

    log_file = _log_path(tag)
    started = datetime.now(TAIPEI).isoformat(timespec="seconds")
    _append_log(
        log_file,
        f"=== DailyPaperCut auto window @ {started} days={args.days} force={args.force} ===",
    )
    _append_log(log_file, "dates: " + ", ".join(keys))

    planned = []
    skipped = []
    for k in keys:
        if not args.force and _already_generated(k):
            skipped.append(k)
        else:
            planned.append(k)

    print(f"視窗：{keys[0]} … {keys[-1]}（共 {len(keys)} 天）")
    print(f"已有產出略過：{len(skipped)} → {skipped or '—'}")
    print(f"待產生：{len(planned)} → {planned or '—'}")
    _append_log(log_file, f"SKIP {skipped}")
    _append_log(log_file, f"PLAN {planned}")

    if not planned:
        print("無需產生（未來視窗都已備好）")
        _append_log(log_file, "DONE nothing to do")
        return 0

    results = []
    failures = 0
    for yyyymmdd in planned:
        is_today = yyyymmdd == today
        print(
            f"\n--- 產生 {yyyymmdd}"
            f"{'（今天）' if is_today else '（預產／YouTube 排程該日 00:00 公開）'} ---"
        )
        try:
            summary = _generate_one(yyyymmdd, is_today=is_today, force=args.force, log_file=log_file)
        except Exception:
            err = traceback.format_exc()
            print(err, file=sys.stderr)
            _append_log(log_file, f"FAIL {yyyymmdd}\n{err}")
            failures += 1
            results.append({"ok": False, "date": yyyymmdd, "error": "exception"})
            continue

        results.append(summary)
        print(json.dumps(summary, ensure_ascii=False, indent=2))
        _append_log(log_file, json.dumps(summary, ensure_ascii=False, indent=2))
        if not summary.get("ok"):
            failures += 1

    wrap = {
        "ok": failures == 0,
        "generated": [r.get("date") for r in results if r.get("ok")],
        "failed": [r.get("date") for r in results if not r.get("ok")],
        "skipped": skipped,
        "log": str(log_file),
    }
    print("\n=== 摘要 ===")
    print(json.dumps(wrap, ensure_ascii=False, indent=2))
    _append_log(log_file, "SUMMARY\n" + json.dumps(wrap, ensure_ascii=False, indent=2))
    return 0 if failures == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
