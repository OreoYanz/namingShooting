"""Shared 「內容日 00:00 台北」公開排程計畫（YouTube / Facebook 共用概念）。"""
from __future__ import annotations

import os
from datetime import datetime
from typing import Any, Dict, Optional
from zoneinfo import ZoneInfo

TAIPEI = ZoneInfo("Asia/Taipei")

# Meta：排程至少約 10 分鐘後；Reels 最遠約 29 天
META_MIN_AHEAD_SEC = 10 * 60
META_MAX_AHEAD_SEC = 29 * 24 * 60 * 60


def _env(name: str, default: str = "") -> str:
    return (os.getenv(name) or default).strip()


def schedule_public_enabled(env_key: str = "META_SCHEDULE_PUBLIC", default: str = "true") -> bool:
    return _env(env_key, default).lower() not in ("0", "false", "no", "off")


def content_day_midnight_taipei(yyyymmdd: str) -> datetime:
    return datetime.strptime(str(yyyymmdd), "%Y%m%d").replace(
        hour=0, minute=0, second=0, microsecond=0, tzinfo=TAIPEI
    )


def meta_publish_plan(yyyymmdd: str) -> Dict[str, Any]:
    """
    Facebook／Meta 排程：
    - 內容日 00:00（台北）若在可排程視窗內 → scheduled + unix timestamp
    - 已過／太近／太遠 → immediate（立刻公開）
    """
    day = content_day_midnight_taipei(yyyymmdd)
    now = datetime.now(TAIPEI)
    target_iso = day.isoformat()
    unix = int(day.timestamp())

    if not schedule_public_enabled("META_SCHEDULE_PUBLIC", "true"):
        return {
            "mode": "immediate",
            "scheduled": False,
            "scheduledPublicAt": target_iso,
            "scheduled_publish_time": None,
        }

    ahead = (day - now).total_seconds()
    if ahead < META_MIN_AHEAD_SEC or ahead > META_MAX_AHEAD_SEC:
        return {
            "mode": "immediate",
            "scheduled": False,
            "scheduledPublicAt": target_iso,
            "scheduled_publish_time": None,
            "reason": "outside_meta_window" if ahead > 0 else "past",
        }

    return {
        "mode": "scheduled",
        "scheduled": True,
        "scheduledPublicAt": target_iso,
        "scheduled_publish_time": unix,
    }
