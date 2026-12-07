#!/usr/bin/env python3
"""Generate ASSET_INVENTORY / ASSET_REFERENCE_REPORT / ASSET_SYNC_REPORT."""
from __future__ import annotations

import hashlib
import re
from collections import defaultdict
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
DOCS = ROOT / "docs"

IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".ico", ".bmp", ".avif"}
FONT_EXTS = {".woff", ".woff2", ".ttf", ".otf", ".eot"}
SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__", ".cursor", "AgentStores"}

URL_IN_CSS = re.compile(
    r"""url\(\s*['"]?([^'")]+)['"]?\s*\)""",
    re.I,
)
# src/href and common CSS/JS asset-ish paths
ATTR_REF = re.compile(
    r"""(?:src|href|data-src|poster|content)\s*=\s*['"]([^'"]+)['"]""",
    re.I,
)
JS_STRING_PATH = re.compile(
    r"""['"]((?:\.?\.?/)?(?:assets|css|js|images?|fonts?|img)/[^'"]+\.(?:png|jpe?g|gif|webp|svg|ico|woff2?|ttf|otf|eot))['"]""",
    re.I,
)
META_IMAGE = re.compile(
    r"""(?:og:image|twitter:image)[^>]*content\s*=\s*['"]([^'"]+)['"]""",
    re.I,
)


def should_skip(path: Path) -> bool:
    return any(part in SKIP_DIRS for part in path.parts)


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


def human_size(n: int) -> str:
    if n < 1024:
        return f"{n} B"
    if n < 1024**2:
        return f"{n / 1024:.1f} KB"
    return f"{n / 1024**2:.2f} MB"


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def collect_assets() -> list[Path]:
    found: list[Path] = []
    for path in ROOT.rglob("*"):
        if not path.is_file() or should_skip(path):
            continue
        if path.suffix.lower() in IMAGE_EXTS | FONT_EXTS:
            found.append(path)
    return sorted(found, key=lambda p: rel(p).lower())


def classify(path: Path) -> str:
    ext = path.suffix.lower()
    if ext in FONT_EXTS:
        return "font"
    if ext == ".ico" or "icon" in path.name.lower() or "favicon" in path.name.lower():
        return "icon"
    if ext == ".svg" and ("icon" in path.name.lower() or path.parent.name.lower() in {"icons", "icon"}):
        return "icon"
    return "image"


def write_inventory(assets: list[Path]) -> Path:
    lines = [
        "# ASSET_INVENTORY",
        "",
        f"- 產生日期：{date.today().isoformat()}",
        f"- 專案根目錄：`{ROOT}`",
        f"- 檔案總數：{len(assets)}",
        "",
        "| 相對路徑 | 類型 | 副檔名 | 位元組 | 大小 |",
        "|----------|------|--------|--------|------|",
    ]
    total = 0
    by_type: dict[str, int] = defaultdict(int)
    by_type_bytes: dict[str, int] = defaultdict(int)
    for p in assets:
        size = p.stat().st_size
        total += size
        kind = classify(p)
        by_type[kind] += 1
        by_type_bytes[kind] += size
        lines.append(
            f"| `{rel(p)}` | {kind} | {p.suffix.lower() or '(none)'} | {size} | {human_size(size)} |"
        )
    lines.extend(
        [
            "",
            "## 合計",
            "",
            f"- 總大小：{total} bytes（{human_size(total)}）",
        ]
    )
    for kind in sorted(by_type):
        lines.append(
            f"- {kind}：{by_type[kind]} 檔，{human_size(by_type_bytes[kind])}"
        )
    lines.append("")
    out = ROOT / "ASSET_INVENTORY.md"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    return out


def resolve_ref(source: Path, raw: str) -> tuple[str, Path | None]:
    raw = raw.strip()
    if not raw or raw.startswith(("data:", "blob:", "javascript:", "mailto:", "tel:", "#")):
        return raw, None
    # protocol-relative or absolute URL
    if re.match(r"^[a-z][a-z0-9+.-]*:", raw, re.I) or raw.startswith("//"):
        # map known site absolute URLs to local docs/site
        m = re.match(
            r"https?://mingxu\.mingxu\.workers\.dev(/[^?#]*)",
            raw,
            re.I,
        )
        if m:
            path_part = m.group(1).lstrip("/")
            for base in (DOCS, SITE, ROOT):
                cand = base / path_part
                if cand.is_file():
                    return raw, cand
            return raw, None
        return raw, None

    # root-absolute path like /assets/logo.png
    if raw.startswith("/"):
        path_part = raw.split("?", 1)[0].split("#", 1)[0].lstrip("/")
        for base in (DOCS, SITE, ROOT):
            cand = base / path_part
            if cand.is_file():
                return raw, cand
        return raw, None

    # relative to source file
    cleaned = raw.split("?", 1)[0].split("#", 1)[0]
    try:
        cand = (source.parent / cleaned).resolve()
        if cand.is_file() and (ROOT == cand or ROOT in cand.parents):
            return raw, cand
    except OSError:
        pass
    # try site/docs roots for bare assets/...
    for base in (SITE, DOCS, ROOT):
        cand = base / cleaned.lstrip("./")
        if cand.is_file():
            return raw, cand
    return raw, None


def is_asset_like(ref: str) -> bool:
    path = ref.split("?", 1)[0].split("#", 1)[0].lower()
    if path.startswith(("data:", "blob:", "javascript:", "mailto:", "tel:", "#")):
        return False
    # skip pure page html links unless under assets
    ext = Path(path).suffix
    if ext in IMAGE_EXTS | FONT_EXTS:
        return True
    if "/assets/" in path.replace("\\", "/") or path.startswith("assets/"):
        return True
    if any(x in path for x in ("/fonts/", "/images/", "/img/", "/icons/")):
        return True
    return False


def scan_references() -> list[dict]:
    rows: list[dict] = []
    patterns = {".html", ".css", ".js"}
    for path in ROOT.rglob("*"):
        if not path.is_file() or should_skip(path):
            continue
        if path.suffix.lower() not in patterns:
            continue
        # focus on site/docs web trees + root html if any; still scan whole project web-ish
        if not any(part in {"site", "docs"} for part in path.parts):
            # also allow scripts that may embed paths? user asked HTML CSS JS — include all
            pass
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue

        refs: set[str] = set()
        if path.suffix.lower() == ".css":
            refs.update(URL_IN_CSS.findall(text))
        if path.suffix.lower() in {".html", ".js"}:
            refs.update(ATTR_REF.findall(text))
            refs.update(JS_STRING_PATH.findall(text))
        if path.suffix.lower() == ".html":
            refs.update(META_IMAGE.findall(text))
            refs.update(URL_IN_CSS.findall(text))

        for raw in sorted(refs):
            if not is_asset_like(raw):
                continue
            _, resolved = resolve_ref(path, raw)
            rows.append(
                {
                    "source": rel(path),
                    "ref": raw,
                    "resolved": rel(resolved) if resolved else "",
                    "found": bool(resolved),
                }
            )
    return rows


def write_reference_report(rows: list[dict]) -> Path:
    found_n = sum(1 for r in rows if r["found"])
    missing_n = len(rows) - found_n
    lines = [
        "# ASSET_REFERENCE_REPORT",
        "",
        f"- 產生日期：{date.today().isoformat()}",
        f"- 掃描範圍：專案內 `.html` / `.css` / `.js`",
        f"- 引用筆數（圖片／圖示／字型／assets 路徑）：{len(rows)}",
        f"- 找得到：{found_n}",
        f"- 找不到：{missing_n}",
        "",
        "## 找不到的引用",
        "",
    ]
    missing = [r for r in rows if not r["found"]]
    if not missing:
        lines.append("（無）")
    else:
        lines.extend(
            [
                "| 來源檔 | 引用路徑 |",
                "|--------|----------|",
            ]
        )
        for r in missing:
            lines.append(f"| `{r['source']}` | `{r['ref']}` |")

    lines.extend(
        [
            "",
            "## 全部引用明細",
            "",
            "| 來源檔 | 引用路徑 | 解析到的專案檔 | 狀態 |",
            "|--------|----------|----------------|------|",
        ]
    )
    for r in rows:
        status = "✅ 找到" if r["found"] else "❌ 缺失"
        resolved = f"`{r['resolved']}`" if r["resolved"] else "—"
        lines.append(
            f"| `{r['source']}` | `{r['ref']}` | {resolved} | {status} |"
        )
    lines.append("")
    out = ROOT / "ASSET_REFERENCE_REPORT.md"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    return out


def list_asset_files(folder: Path) -> dict[str, Path]:
    if not folder.is_dir():
        return {}
    out: dict[str, Path] = {}
    for p in folder.rglob("*"):
        if p.is_file():
            out[p.relative_to(folder).as_posix()] = p
    return out


def write_sync_report() -> Path:
    site_map = list_asset_files(SITE / "assets")
    docs_map = list_asset_files(DOCS / "assets")
    only_site = sorted(set(site_map) - set(docs_map))
    only_docs = sorted(set(docs_map) - set(site_map))
    both = sorted(set(site_map) & set(docs_map))

    same: list[str] = []
    differ: list[tuple[str, int, int, str, str]] = []
    for key in both:
        sp, dp = site_map[key], docs_map[key]
        ss, ds = sp.stat().st_size, dp.stat().st_size
        sh, dh = sha256(sp), sha256(dp)
        if sh == dh:
            same.append(key)
        else:
            differ.append((key, ss, ds, sh[:12], dh[:12]))

    lines = [
        "# ASSET_SYNC_REPORT",
        "",
        f"- 產生日期：{date.today().isoformat()}",
        f"- `site/assets/` 檔案數：{len(site_map)}",
        f"- `docs/assets/` 檔案數：{len(docs_map)}",
        f"- 兩邊都有且內容相同：{len(same)}",
        f"- 兩邊都有但內容不同：{len(differ)}",
        f"- 僅 site：{len(only_site)}",
        f"- 僅 docs：{len(only_docs)}",
        "",
        "## 僅存在於 site/assets/",
        "",
    ]
    if only_site:
        lines.extend(["| 相對路徑（相對 assets/） | 大小 |", "|--------------------------|------|"])
        for k in only_site:
            lines.append(f"| `{k}` | {human_size(site_map[k].stat().st_size)} |")
    else:
        lines.append("（無）")

    lines.extend(["", "## 僅存在於 docs/assets/", ""])
    if only_docs:
        lines.extend(["| 相對路徑（相對 assets/） | 大小 |", "|--------------------------|------|"])
        for k in only_docs:
            lines.append(f"| `{k}` | {human_size(docs_map[k].stat().st_size)} |")
    else:
        lines.append("（無）")

    lines.extend(["", "## 兩邊都有但雜湊／大小不同", ""])
    if differ:
        lines.extend(
            [
                "| 相對路徑 | site 大小 | docs 大小 | site sha256 前綴 | docs sha256 前綴 |",
                "|----------|-----------|-----------|-------------------|------------------|",
            ]
        )
        for k, ss, ds, sh, dh in differ:
            lines.append(
                f"| `{k}` | {human_size(ss)} | {human_size(ds)} | `{sh}` | `{dh}` |"
            )
    else:
        lines.append("（無）")

    lines.extend(["", "## 兩邊一致的檔案", ""])
    if same:
        lines.extend(["| 相對路徑 | 大小 |", "|----------|------|"])
        for k in same:
            lines.append(f"| `{k}` | {human_size(site_map[k].stat().st_size)} |")
    else:
        lines.append("（無）")
    lines.append("")
    out = ROOT / "ASSET_SYNC_REPORT.md"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    return out


def main() -> None:
    assets = collect_assets()
    inv = write_inventory(assets)
    refs = scan_references()
    ref = write_reference_report(refs)
    sync = write_sync_report()
    print(f"wrote {inv}")
    print(f"wrote {ref} ({len(refs)} refs)")
    print(f"wrote {sync}")


if __name__ == "__main__":
    main()
