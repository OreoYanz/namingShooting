"""YouTube Shorts upload via YouTube Data API v3."""
from __future__ import annotations

import os
import pickle
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional

from .. import ROOT, day_dir, load_json

SCOPES = ["https://www.googleapis.com/auth/youtube.upload"]
DEFAULT_TOKEN = ROOT / "config" / "youtube_token.json"
DEFAULT_CLIENT = ROOT / "config" / "youtube_client_secret.json"

# 憑證／refresh 失效時的常見錯誤字樣
_AUTH_ERROR_MARKERS = (
    "invalid_grant",
    "token has been expired or revoked",
    "expired or revoked",
    "refresh_token",
    "invalid_client",
    "access_denied",
    "login required",
    "無法讀取 youtube token",
    "尚未授權 youtube",
    "憑證已失效",
)


def _env(name: str, default: str = "") -> str:
    return (os.getenv(name) or default).strip()


def youtube_ready() -> bool:
    """True if a usable token file exists (or client secret for first auth)."""
    return _token_path().exists() or youtube_configured()


def youtube_configured() -> bool:
    token = Path(_env("YOUTUBE_TOKEN_FILE") or str(DEFAULT_TOKEN))
    client = Path(_env("YOUTUBE_CLIENT_SECRETS") or str(DEFAULT_CLIENT))
    if token.exists():
        return True
    if client.exists():
        return True
    return bool(_env("YOUTUBE_CLIENT_ID") and _env("YOUTUBE_CLIENT_SECRET"))


def _token_path() -> Path:
    return Path(_env("YOUTUBE_TOKEN_FILE") or str(DEFAULT_TOKEN))


def _client_secrets_path() -> Path:
    return Path(_env("YOUTUBE_CLIENT_SECRETS") or str(DEFAULT_CLIENT))


def _load_credentials():
    """Load OAuth credentials; refresh if needed. Raises if missing."""
    try:
        from google.auth.transport.requests import Request
        from google.oauth2.credentials import Credentials
    except ImportError as e:
        raise RuntimeError(
            "缺少 YouTube 套件，請執行：pip install google-api-python-client google-auth-oauthlib google-auth-httplib2"
        ) from e

    token_path = _token_path()
    creds = None
    if token_path.exists():
        try:
            creds = Credentials.from_authorized_user_file(str(token_path), SCOPES)
        except Exception:
            # legacy pickle fallback
            try:
                with token_path.open("rb") as fh:
                    creds = pickle.load(fh)
            except Exception as e:
                raise RuntimeError(f"無法讀取 YouTube token：{token_path}（{e}）") from e

    if creds and creds.expired and creds.refresh_token:
        try:
            creds.refresh(Request())
            token_path.parent.mkdir(parents=True, exist_ok=True)
            token_path.write_text(creds.to_json(), encoding="utf-8")
            return creds
        except Exception:
            # refresh 失敗（常見 invalid_grant）→ 交由上層重新授權
            creds = None

    if creds and creds.valid:
        return creds

    raise RuntimeError(
        "尚未授權 YouTube 或憑證已失效。請執行：python youtube_auth.py（見 docs/YOUTUBE_SETUP.md）"
    )


def _is_credential_error(err: Any) -> bool:
    text = str(err or "").strip().lower()
    if not text:
        return False
    return any(m in text for m in _AUTH_ERROR_MARKERS)


def _auto_reauth_enabled() -> bool:
    return _env("YOUTUBE_AUTO_REAUTH", "true").lower() not in ("0", "false", "no", "off")


def reauthorize_youtube() -> Dict[str, Any]:
    """
    執行 `python youtube_auth.py` 重新取得 OAuth token。
    需要本機可開瀏覽器並完成登入；排程若無人值守可能卡住或失敗。
    """
    if not _auto_reauth_enabled():
        return {
            "ok": False,
            "skipped": True,
            "error": "YOUTUBE_AUTO_REAUTH=false，略過自動重新授權",
        }

    script = ROOT / "youtube_auth.py"
    if not script.exists():
        return {"ok": False, "error": f"找不到 {script}"}

    try:
        proc = subprocess.run(
            [sys.executable, str(script)],
            cwd=str(ROOT),
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=int(_env("YOUTUBE_REAUTH_TIMEOUT_SEC", "600") or "600"),
        )
    except subprocess.TimeoutExpired:
        return {
            "ok": False,
            "error": "youtube_auth.py 逾時（瀏覽器授權未完成？）",
        }
    except Exception as e:
        return {"ok": False, "error": str(e)}

    out = ((proc.stdout or "") + "\n" + (proc.stderr or "")).strip()
    if proc.returncode != 0:
        return {
            "ok": False,
            "error": f"youtube_auth.py exit {proc.returncode}",
            "log": out[-2000:] if out else "",
        }
    if not _token_path().exists():
        return {"ok": False, "error": "授權結束但找不到 youtube_token.json", "log": out[-2000:]}
    return {"ok": True, "log": out[-1000:] if out else ""}


def build_youtube_service():
    from googleapiclient.discovery import build

    creds = _load_credentials()
    return build("youtube", "v3", credentials=creds, cache_discovery=False)


def _title_from_daily(yyyymmdd: str, daily: Dict[str, Any], caption: str) -> str:
    custom = _env("YOUTUBE_TITLE_TEMPLATE")
    roc = daily.get("rocDate") or yyyymmdd
    theme = daily.get("mainTheme") or daily.get("fortuneLevel") or "每日吉祥"
    level = daily.get("fortuneLevel") or ""
    if custom:
        title = (
            custom.replace("{date}", yyyymmdd)
            .replace("{roc}", str(roc))
            .replace("{theme}", str(theme))
            .replace("{level}", str(level))
        )
    else:
        title = f"名序｜每日吉祥 {roc}｜{theme}"
        if level and level not in title:
            title = f"名序｜今日{level} {roc}｜{theme}"
    if "#Shorts" not in title and "#shorts" not in title.lower():
        title = title.strip() + " #Shorts"
    # YouTube title max ~100 chars
    return title[:100]


def _tags() -> List[str]:
    raw = _env("YOUTUBE_TAGS", "名序,每日吉祥,剪紙,Shorts,運勢,宜忌")
    tags = [t.strip() for t in raw.replace("，", ",").split(",") if t.strip()]
    if "Shorts" not in tags and "shorts" not in [t.lower() for t in tags]:
        tags.append("Shorts")
    return tags[:15]


def _schedule_public_enabled() -> bool:
    return _env("YOUTUBE_SCHEDULE_PUBLIC", "true").lower() not in ("0", "false", "no", "off")


def publish_plan_for_day(yyyymmdd: str) -> Dict[str, Any]:
    """
    依內容日排程公開：該日台北時間 00:00。
    - 未來：private + publishAt（到點自動變 public）
    - 已過：立即 public
    """
    from datetime import datetime
    from zoneinfo import ZoneInfo

    taipei = ZoneInfo("Asia/Taipei")
    day = datetime.strptime(str(yyyymmdd), "%Y%m%d").replace(
        hour=0, minute=0, second=0, microsecond=0, tzinfo=taipei
    )
    now = datetime.now(taipei)
    target = day.isoformat()

    if _schedule_public_enabled() and day > now:
        return {
            "privacy": "private",
            "publishAt": target,
            "scheduledPublicAt": target,
            "mode": "scheduled",
        }

    privacy = (_env("YOUTUBE_PRIVACY", "public") or "public").lower()
    if _schedule_public_enabled():
        # 內容日 0:00 已過 → 直接公開
        privacy = "public"
    if privacy not in ("public", "unlisted", "private"):
        privacy = "public"
    return {
        "privacy": privacy,
        "publishAt": None,
        "scheduledPublicAt": target,
        "mode": "immediate",
    }


def upload_short(
    *,
    video_path: Path,
    title: str,
    description: str,
    tags: Optional[List[str]] = None,
    privacy: Optional[str] = None,
    publish_at: Optional[str] = None,
    category_id: str = "22",
) -> Dict[str, Any]:
    """
    Upload a vertical short MP4. Returns {ok, videoId, url, ...}.
    publish_at：RFC3339；若有值，YouTube 要求 privacy=private，到點自動公開。
    """
    path = Path(video_path)
    if not path.exists():
        return {"ok": False, "error": f"找不到影片：{path}"}

    privacy = (privacy or _env("YOUTUBE_PRIVACY", "public")).lower()
    if privacy not in ("public", "unlisted", "private"):
        privacy = "public"

    # 排程公開：API 規定必須先 private + publishAt
    if publish_at:
        privacy = "private"

    try:
        from googleapiclient.http import MediaFileUpload

        youtube = build_youtube_service()
        status: Dict[str, Any] = {
            "privacyStatus": privacy,
            "selfDeclaredMadeForKids": False,
        }
        if publish_at:
            status["publishAt"] = publish_at
        body = {
            "snippet": {
                "title": title[:100],
                "description": (description or "")[:5000],
                "tags": tags or _tags(),
                "categoryId": category_id or _env("YOUTUBE_CATEGORY_ID", "22"),
            },
            "status": status,
        }
        media = MediaFileUpload(str(path), mimetype="video/mp4", resumable=True, chunksize=1024 * 1024)
        request = youtube.videos().insert(part="snippet,status", body=body, media_body=media)
        response = None
        while response is None:
            _status, response = request.next_chunk()
            # status may be None on final
        video_id = response.get("id")
        return {
            "ok": True,
            "channel": "youtube",
            "kind": "short",
            "videoId": video_id,
            "url": f"https://youtube.com/shorts/{video_id}" if video_id else None,
            "privacy": privacy,
            "publishAt": publish_at,
            "title": title,
            "raw": {"id": video_id},
        }
    except Exception as e:
        return {"ok": False, "channel": "youtube", "error": str(e)}


def publish_day(yyyymmdd: str) -> Dict[str, Any]:
    """Upload that day's short MP4 with social/youtube.txt caption."""
    if not youtube_configured() and not _token_path().exists():
        return {
            "ok": False,
            "skipped": True,
            "channel": "youtube",
            "error": "尚未設定 YouTube OAuth（見 docs/YOUTUBE_SETUP.md）",
        }

    base = day_dir(yyyymmdd)
    mp4 = base / "short" / f"daily_{yyyymmdd}.mp4"
    caption_path = base / "social" / "youtube.txt"
    caption = caption_path.read_text(encoding="utf-8").strip() if caption_path.exists() else ""
    daily = {}
    daily_p = base / "data" / "daily.json"
    if daily_p.exists():
        daily = load_json(daily_p)

    title = _title_from_daily(yyyymmdd, daily, caption)
    desc = caption
    if "#Shorts" not in desc and "#shorts" not in desc.lower():
        desc = (desc + "\n\n#Shorts #名序 #每日吉祥").strip()

    plan = publish_plan_for_day(yyyymmdd)

    def _do_upload() -> Dict[str, Any]:
        r = upload_short(
            video_path=mp4,
            title=title,
            description=desc,
            privacy=plan["privacy"],
            publish_at=plan.get("publishAt"),
        )
        if isinstance(r, dict):
            r["scheduleMode"] = plan.get("mode")
            r["scheduledPublicAt"] = plan.get("scheduledPublicAt")
        return r

    result = _do_upload()
    if result.get("ok"):
        return result

    # 憑證失效：自動跑 youtube_auth.py 後重試一次
    if not _is_credential_error(result.get("error")):
        return result

    reauth = reauthorize_youtube()
    result["reauthAttempted"] = True
    result["reauth"] = reauth
    if not reauth.get("ok"):
        result["error"] = (
            f"{result.get('error')}; 自動重新授權未完成："
            f"{reauth.get('error') or '未知錯誤'}"
        )
        return result

    retry = _do_upload()
    retry["reauthed"] = True
    retry["previousError"] = result.get("error")
    retry["reauth"] = {"ok": True}
    return retry
