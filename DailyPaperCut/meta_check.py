#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""檢查 Meta／Facebook 憑證是否可用（讀 .env）。"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

from dotenv import load_dotenv

load_dotenv(ROOT / ".env", override=True)

from engine.publishers.meta_config import load_meta_config  # noqa: E402
from engine.publishers.meta_http import request_json  # noqa: E402
from engine.publishers.schedule_public import meta_publish_plan  # noqa: E402


def main() -> int:
    cfg = load_meta_config()
    print("=== Meta config ===")
    print(json.dumps(cfg.summary(), ensure_ascii=False, indent=2))

    if not cfg.page_id or not cfg.page_token:
        print()
        print("尚未就緒：請在 .env 填 META_PAGE_ID、META_PAGE_ACCESS_TOKEN")
        print("步驟見 docs/META_SETUP.md")
        return 1

    url = f"https://graph.facebook.com/{cfg.graph_version}/{cfg.page_id}"
    ok, payload, status = request_json(
        "GET",
        url,
        params={
            "fields": "id,name,fan_count,instagram_business_account",
            "access_token": cfg.page_token,
        },
    )
    print()
    print("=== Page probe ===")
    print("http", status, "ok", ok)
    print(json.dumps(payload, ensure_ascii=False, indent=2)[:2000])
    if not ok:
        print()
        print("Token／Page ID 無效或權限不足。請重取長期 Page Token（docs/META_SETUP.md §4）。")
        return 2

    from datetime import datetime
    from zoneinfo import ZoneInfo

    today = datetime.now(ZoneInfo("Asia/Taipei")).strftime("%Y%m%d")
    print()
    print("=== schedule sample ===")
    print("today", today, meta_publish_plan(today))
    # tomorrow-ish
    from datetime import timedelta

    nxt = (datetime.now(ZoneInfo("Asia/Taipei")) + timedelta(days=1)).strftime("%Y%m%d")
    print("next ", nxt, meta_publish_plan(nxt))

    print()
    print("Facebook ready。接著在 .env 設：")
    print("  AUTO_PUBLISH_META=facebook")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
