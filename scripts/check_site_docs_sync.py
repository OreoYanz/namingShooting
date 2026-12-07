#!/usr/bin/env python3
"""
Compare site/ (edit source) vs docs/ (publish root).
Read-only: never overwrite files. Exit 0 if OK, 1 if differences/missing.
"""
from __future__ import annotations

import argparse
import hashlib
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
DOCS = ROOT / "docs"
BASE = "https://mingxu.mingxu.workers.dev"

REQUIRED_HTML = [
    "index.html",
    "about.html",
    "newborn.html",
    "rename.html",
    "liunian.html",
    "faq.html",
    "contact.html",
    "works.html",
    "daily.html",
    "privacy.html",
    "404.html",
    "sitemap.html",
    "knowledge/index.html",
    "names/index.html",
    "tools/index.html",
    "guides/index.html",
]

KNOWLEDGE_ARTICLE_GLOB = "knowledge/*.html"

REQUIRED_ASSETS = [
    "css/site.css",
    "js/layout.js",
    "js/site.js",
    "js/tracking.js",
    "js/tracking-config.js",
    "js/daily.js",
    "assets/logo.png",
]

COMPARE_TEXT = [
    "index.html",
    "knowledge/index.html",
    "names/index.html",
    "tools/index.html",
    "404.html",
    "sitemap.html",
    "css/site.css",
    "js/layout.js",
    "js/site.js",
]


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def normalize_text(raw: str) -> str:
    return raw.replace("\r\n", "\n").replace("\r", "\n").strip()


def main() -> int:
    parser = argparse.ArgumentParser(description="Check site/ vs docs/ sync (read-only)")
    parser.add_argument("--report", default="", help="Optional markdown report path")
    args = parser.parse_args()

    lines: list[str] = []
    errors = 0

    def fail(msg: str) -> None:
        nonlocal errors
        errors += 1
        lines.append(f"- ❌ {msg}")

    def ok(msg: str) -> None:
        lines.append(f"- ✅ {msg}")

    lines.append("# site/docs 同步檢查報告")
    lines.append("")
    lines.append(f"- site: `{SITE}`")
    lines.append(f"- docs: `{DOCS}`")
    lines.append("")

    lines.append("## 必要 HTML")
    for rel in REQUIRED_HTML:
        sp, dp = SITE / rel, DOCS / rel
        if not sp.exists():
            fail(f"site 缺少 {rel}")
        elif not dp.exists():
            fail(f"docs 缺少 {rel}")
        else:
            ok(f"兩邊皆有 {rel}")
    lines.append("")

    lines.append("## knowledge 文章同步")
    site_arts = sorted(
        p.name for p in (SITE / "knowledge").glob("*.html") if p.name != "index.html"
    )
    docs_arts = sorted(
        p.name for p in (DOCS / "knowledge").glob("*.html") if p.name != "index.html"
    )
    if site_arts != docs_arts:
        fail(f"knowledge 文章清單不同 site={len(site_arts)} docs={len(docs_arts)}")
    else:
        ok(f"knowledge 文章兩邊皆 {len(site_arts)} 篇")
    for name in site_arts:
        sp, dp = SITE / "knowledge" / name, DOCS / "knowledge" / name
        if not dp.exists():
            fail(f"docs 缺少 knowledge/{name}")
        elif sha256(sp) != sha256(dp):
            fail(f"內容不同 knowledge/{name}")
        else:
            ok(f"一致 knowledge/{name}")
    lines.append("")

    lines.append("## CSS / JS / 圖片")
    for rel in REQUIRED_ASSETS:
        sp, dp = SITE / rel, DOCS / rel
        if not sp.exists():
            fail(f"site 缺少 {rel}")
        elif not dp.exists():
            fail(f"docs 缺少 {rel}")
        elif sha256(sp) != sha256(dp):
            # Binary assets may diverge historically; report as warning for logo,
            # fail for CSS/JS which must match for Phase 1.
            if rel.endswith((".png", ".jpg", ".jpeg", ".gif", ".webp", ".svg", ".ico")):
                lines.append(f"- ⚠️ 內容不同 {rel}（報告不覆蓋；請人工確認後再同步）")
            else:
                fail(f"內容不同 {rel}")
        else:
            ok(f"一致 {rel}")
    lines.append("")

    lines.append("## 主要頁面內容比對")
    for rel in COMPARE_TEXT:
        sp, dp = SITE / rel, DOCS / rel
        if not sp.exists() or not dp.exists():
            continue
        a = normalize_text(sp.read_text(encoding="utf-8", errors="replace"))
        b = normalize_text(dp.read_text(encoding="utf-8", errors="replace"))
        if a != b:
            fail(f"文字內容差異 {rel}（site {len(a)} chars / docs {len(b)} chars）")
        else:
            ok(f"文字一致 {rel}")
    lines.append("")

    lines.append("## Sitemap 必要網址")
    sm = DOCS / "sitemap.xml"
    if not sm.exists():
        fail("docs/sitemap.xml 不存在")
        body = ""
    else:
        body = sm.read_text(encoding="utf-8", errors="replace")
        ok("docs/sitemap.xml 存在")
    must = [
        f"{BASE}/",
        f"{BASE}/daily.html",
        f"{BASE}/guides/index.html",
        f"{BASE}/knowledge/index.html",
        f"{BASE}/names/index.html",
        f"{BASE}/tools/index.html",
        f"{BASE}/newborn.html",
        f"{BASE}/rename.html",
        f"{BASE}/liunian.html",
        f"{BASE}/works.html",
        f"{BASE}/sitemap.html",
    ]
    for url in must:
        if url not in body:
            fail(f"sitemap 缺少 {url}")
        else:
            ok(f"sitemap 含 {url}")
    # keep at least some daily history
    daily_count = len(re.findall(r"/daily/\d{8}\.html", body))
    if daily_count < 10:
        fail(f"sitemap daily 歷史過少（找到 {daily_count}）")
    else:
        ok(f"sitemap 含 daily 歷史約 {daily_count} 筆")
    knowledge_count = len(re.findall(r"/knowledge/[a-z0-9\-]+\.html", body))
    # index + articles; expect at least 20 article pages
    if knowledge_count < 20:
        fail(f"sitemap knowledge 文章過少（找到 {knowledge_count}）")
    else:
        ok(f"sitemap 含 knowledge 頁約 {knowledge_count} 筆（不含強制計 index）")
    lines.append("")

    lines.append("## Canonical 正式網域抽查")
    samples = [
        "index.html",
        "knowledge/index.html",
        "names/index.html",
        "tools/index.html",
        "daily.html",
        "guides/index.html",
    ]
    for rel in samples:
        for root, label in ((SITE, "site"), (DOCS, "docs")):
            p = root / rel
            if not p.exists():
                fail(f"{label} 缺少 {rel}")
                continue
            text = p.read_text(encoding="utf-8", errors="replace")
            m = re.search(r'rel="canonical"\s+href="([^"]+)"', text)
            if not m:
                fail(f"{label}/{rel} 無 canonical")
            elif not m.group(1).startswith(BASE):
                fail(f"{label}/{rel} canonical 非正式網域：{m.group(1)}")
            else:
                ok(f"{label}/{rel} canonical OK")
    lines.append("")
    lines.append(f"## 結果：{'通過' if errors == 0 else f'發現 {errors} 項問題'}（本腳本不覆蓋任何檔案）")

    report = "\n".join(lines) + "\n"
    print(report)
    if args.report:
        out = Path(args.report)
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(report, encoding="utf-8", newline="\n")
        print(f"wrote {out}")
    return 0 if errors == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
