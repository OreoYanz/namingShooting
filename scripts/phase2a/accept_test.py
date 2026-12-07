#!/usr/bin/env python3
"""Phase 2A acceptance checks (stricter review edition)."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BASE = "https://mingxu.mingxu.workers.dev"
sys.path.insert(0, str(Path(__file__).resolve().parent))
from articles_01_10 import ARTICLES as A1
from articles_11_20 import ARTICLES as A2
from articles_annual import ANNUAL_ARTICLES

EVERGREEN = A1 + A2
ANNUAL = ANNUAL_ARTICLES
ARTICLES = EVERGREEN + ANNUAL
errors: list[str] = []
warnings: list[str] = []

CALC_EXPECT = {
    "wuge-calculation": [
        "林子安",
        "天格",
        "人格",
        "地格",
        "外格",
        "總格",
        "8 + 1",
        "17",
        "王 5",
        "5 + 1 = 6",
        "5 + 8 = 13",
    ],
    "name-stroke-count": ["林", "王", "子", "安", "明", "康熙", "王</td><td>5"],
    "name-auspicious-analysis": [
        "林子安",
        "林明宇",
        "天格",
        "人格",
        "地格",
        "外格",
        "總格",
        "17",
        "22",
        "天9人16地14外7總22",
    ],
}

# Official / citation sources must appear inside real <a href="...">, not bare text.
SOURCE_HREF_EXPECT = {
    "rename-preparation": ["law.moj.gov.tw", "ris.gov.tw"],
    "choosing-chinese-characters": ["dict.concised.moe.edu.tw", "dict.variants.moe.edu.tw"],
    "name-stroke-count": [
        "hanyuzidian.net/kangxi/26519.html",  # 林
        "hanyuzidian.net/kangxi/29579.html",  # 王
        "hanyuzidian.net/kangxi/23376.html",  # 子
        "hanyuzidian.net/kangxi/23433.html",  # 安
        "hanyuzidian.net/kangxi/26126.html",  # 明
    ],
    "2026-year-end-guide": [
        "www-ws.gov.taipei",
        "dgpa.gov.tw/information",
        "b3f2c62b-8de9-4e29-b8ea-64069be0cc2b",
    ],
    "2027-dingwei-year-guide": [
        "www-ws.gov.taipei",
        "dgpa.gov.tw/information",
        "b3f2c62b-8de9-4e29-b8ea-64069be0cc2b",
    ],
}

SOFT_MIN_CHARS = {
    "wuge-calculation": 2000,
    "name-stroke-count": 1800,
    "newborn-naming-start": 1800,
    "2026-year-end-guide": 2000,
    "2027-dingwei-year-guide": 2200,
    "newborn-bazi-naming": 1600,
    "what-is-bazi": 1600,
    "name-auspicious-analysis": 1500,
    "what-is-liunian": 1300,
    "bazi-liunian": 1400,
}


def fail(m: str) -> None:
    errors.append(m)
    print("FAIL", m)


def warn(m: str) -> None:
    warnings.append(m)
    print("WARN", m)


def ok(m: str) -> None:
    print("OK  ", m)


def extract_jsonld(html: str) -> list[dict]:
    out = []
    for m in re.finditer(
        r'<script type="application/ld\+json">\s*(.*?)\s*</script>', html, re.S
    ):
        out.append(json.loads(m.group(1)))
    return out


def plain_len(html: str) -> int:
    main = re.search(r'<main id="main">(.*?)</main>', html, re.S)
    text = main.group(1) if main else html
    text = re.sub(r"<script.*?</script>", "", text, flags=re.S)
    text = re.sub(r"<[^>]+>", "", text)
    text = re.sub(r"\s+", "", text)
    return len(text)


def hrefs_in(html: str) -> list[str]:
    return re.findall(r'<a\s[^>]*href="([^"]+)"', html, flags=re.I)


def has_href_containing(html: str, needle: str) -> bool:
    return any(needle in href for href in hrefs_in(html))


def has_case_section(html: str) -> bool:
    """Structural case check — not satisfied by a lone keyword spam."""
    if re.search(r'id="case-[^"]+"', html):
        return True
    # Teaching heading that names a case / demo / prep checklist
    if re.search(
        r"<h2[^>]*>[^<]*(假設|示範|教學|完整五格|準備建議|可執行|判讀)",
        html,
    ):
        return True
    # content-table used together with teaching labels
    if 'class="content-table"' in html and re.search(r"假設|示範|教學", html):
        return True
    # Ordered teaching walkthrough
    if re.search(r"<ol>[\s\S]{80,}?</ol>", html) and re.search(
        r"假設條件|假設案例|教學假設|判讀過程|可執行", html
    ):
        return True
    return False


def check_local_links(side: str, page: Path, html: str) -> None:
    for href in re.findall(r'href="([^"]+)"', html):
        if href.startswith(("http://", "https://", "mailto:", "tel:", "#", "data:")):
            continue
        if href.startswith("//"):
            continue
        cleaned = href.split("?", 1)[0].split("#", 1)[0]
        if not cleaned or cleaned.endswith("/"):
            continue
        # only check local site assets / html / css / js
        if not re.search(r"\.(html?|css|js|png|jpe?g|gif|webp|svg|ico)$", cleaned, re.I):
            continue
        target = (page.parent / cleaned).resolve()
        try:
            target.relative_to(ROOT)
        except ValueError:
            fail(f"{side}/{page.name} link escapes root: {href}")
            continue
        if not target.is_file():
            fail(f"{side}/{page.name} broken local link: {href}")


def main() -> int:
    assert len(EVERGREEN) == 20
    assert len(ANNUAL) == 2
    for side in ("site", "docs"):
        for a in ARTICLES:
            slug = a["slug"]
            p = ROOT / side / "knowledge" / f"{slug}.html"
            if not p.exists():
                fail(f"missing {side}/knowledge/{slug}.html")
                continue
            t = p.read_text(encoding="utf-8")

            h1s = re.findall(r"<h1[^>]*>(.*?)</h1>", t, re.S)
            if len(h1s) != 1:
                fail(f"{side}/{slug} H1 count={len(h1s)}")
            else:
                ok(f"{side}/{slug} unique H1")

            if "<title>" not in t:
                fail(f"{side}/{slug} no title")
            if 'name="description"' not in t:
                fail(f"{side}/{slug} no description")

            c = re.search(r'rel="canonical"\s+href="([^"]+)"', t)
            expect = f"{BASE}/knowledge/{slug}.html"
            if not c or c.group(1) != expect:
                fail(f"{side}/{slug} canonical {c.group(1) if c else None}")
            else:
                ok(f"{side}/{slug} canonical")

            if 'property="og:title"' not in t or 'property="og:description"' not in t:
                fail(f"{side}/{slug} missing OG")
            if 'property="og:image"' not in t:
                fail(f"{side}/{slug} missing OG image")

            try:
                blocks = extract_jsonld(t)
            except json.JSONDecodeError as e:
                fail(f"{side}/{slug} JSON-LD invalid: {e}")
                continue

            by_type = {}
            for b in blocks:
                by_type[b.get("@type")] = b
            if "Article" not in by_type:
                fail(f"{side}/{slug} missing Article JSON-LD")
            else:
                art = by_type["Article"]
                for key in ("headline", "url", "description"):
                    if not art.get(key):
                        fail(f"{side}/{slug} Article missing {key}")
            if "BreadcrumbList" not in by_type:
                fail(f"{side}/{slug} missing BreadcrumbList")
            else:
                crumb = by_type["BreadcrumbList"]
                items = crumb.get("itemListElement") or []
                if len(items) < 2:
                    fail(f"{side}/{slug} BreadcrumbList too short")
                else:
                    ok(f"{side}/{slug} JSON-LD fields OK")
            if "FAQPage" in by_type:
                fail(f"{side}/{slug} unexpected FAQPage JSON-LD")

            for href, _ in a.get("related") or []:
                if not (ROOT / side / "knowledge" / href).exists():
                    fail(f"{side}/{slug} broken related {href}")
            for href, _ in a.get("guides") or []:
                if not (p.parent / href).resolve().is_file():
                    fail(f"{side}/{slug} broken guide {href}")

            if "常見問題" not in t or "重點整理" not in t or "相關閱讀" not in t:
                fail(f"{side}/{slug} missing FAQ/takeaways/related section")
            faq_n = len(re.findall(r'<details class="faq-item">', t))
            if faq_n < 3 or faq_n > 6:
                fail(f"{side}/{slug} FAQ count={faq_n} (want 3-6)")

            if 'name="robots"' in t and "noindex" in re.search(
                r'name="robots"\s+content="([^"]+)"', t
            ).group(1):
                fail(f"{side}/{slug} unexpected noindex")

            if not has_case_section(t):
                fail(f"{side}/{slug} missing structural case section")

            for needle in CALC_EXPECT.get(slug, []):
                if needle not in t:
                    fail(f"{side}/{slug} missing calc expect: {needle}")

            for needle in SOURCE_HREF_EXPECT.get(slug, []):
                if not has_href_containing(t, needle):
                    fail(f"{side}/{slug} missing <a href> source: {needle}")

            # 2026 must not keep the old link-less duplicate sources block
            if slug == "2026-year-end-guide" and "台北市政府 2027 曆象相關公開資料" in t:
                fail(f"{side}/{slug} still has duplicate link-less old sources block")

            nchars = plain_len(t)
            soft = SOFT_MIN_CHARS.get(slug)
            if soft and nchars < soft:
                warn(f"{side}/{slug} content length {nchars} < soft min {soft}")

            check_local_links(side, p, t)

    for name in (
        "how-to-choose.html",
        "naming-methods.html",
        "phonology.html",
        "preferred-chars.html",
        "auspicious-days.html",
        "rename-timing.html",
        "rename-reason.html",
        "zibei.html",
        "index.html",
    ):
        for side in ("site", "docs"):
            if (ROOT / side / "guides" / name).exists():
                ok(f"guides preserved {side}/{name}")
            else:
                fail(f"guides missing {side}/{name}")

    sm = (ROOT / "docs" / "sitemap.xml").read_text(encoding="utf-8")
    for a in ARTICLES:
        url = f"{BASE}/knowledge/{a['slug']}.html"
        if url not in sm:
            fail(f"sitemap missing {url}")
        else:
            ok(f"sitemap has {a['slug']}")

    if (ROOT / "DailyPaperCut" / "engine" / "publishers" / "site.py").exists():
        ok("DailyPaperCut site publisher present")
    else:
        fail("DailyPaperCut site publisher missing")

    hub = (ROOT / "site" / "knowledge" / "index.html").read_text(encoding="utf-8")
    for a in ARTICLES:
        if f'{a["slug"]}.html' not in hub:
            fail(f"hub missing link {a['slug']}")
    if "年度專題" not in hub:
        fail("hub missing 年度專題 section")

    y2027 = (ROOT / "site" / "knowledge" / "2027-dingwei-year-guide.html").read_text(
        encoding="utf-8"
    )
    for needle in (
        "09:46",
        "2 月 6 日",
        "丁未",
        "2 月 4 日至 2 月 10 日",
        "民間企業",
    ):
        if needle not in y2027 and needle.replace(" ", "") not in y2027.replace(" ", ""):
            # allow compact date forms in review block
            if needle in ("2 月 6 日", "2 月 4 日至 2 月 10 日") and (
                "2027/2/6" in y2027 or "2/6" in y2027
            ):
                continue
            if needle == "2 月 4 日至 2 月 10 日" and "2/4～2/10" in y2027:
                continue
            fail(f"2027 guide missing fact: {needle}")
    for needle in ("www-ws.gov.taipei", "dgpa.gov.tw/information"):
        if not has_href_containing(y2027, needle):
            fail(f"2027 guide missing <a href> official source: {needle}")
    if "丑未沖" not in (ROOT / "site" / "knowledge" / "bazi-liunian.html").read_text(
        encoding="utf-8"
    ):
        fail("bazi-liunian missing specific branch interaction 丑未沖")
    if "判讀過程" not in (
        ROOT / "site" / "knowledge" / "newborn-bazi-naming.html"
    ).read_text(encoding="utf-8"):
        fail("newborn-bazi-naming missing 判讀過程")

    y2026 = (ROOT / "site" / "knowledge" / "2026-year-end-guide.html").read_text(
        encoding="utf-8"
    )
    for needle in (
        "2027-dingwei-year-guide.html",
        "../liunian.html",
        "民間企業",
    ):
        if needle not in y2026:
            fail(f"2026 guide missing: {needle}")
    for needle in (
        "www-ws.gov.taipei",
        "dgpa.gov.tw/information",
        "b3f2c62b-8de9-4e29-b8ea-64069be0cc2b",
    ):
        if not has_href_containing(y2026, needle):
            fail(f"2026 guide missing <a href> official source: {needle}")
    if y2026.count("資料來源") > 1 and "官方資料來源" in y2026:
        # one official block OK; bare duplicate heading without official id is bad
        if re.search(r"<h2>\s*資料來源（可點擊）\s*</h2>", y2026):
            fail("2026 guide still has old duplicate sources heading")
    if "2026-year-end-guide.html" not in y2027:
        fail("2027 guide should link 2026 guide")
    if "../liunian.html" not in y2027:
        fail("2027 guide should link liunian service")

    # review case ids present
    for slug, marker in (
        ("newborn-bazi-naming", 'id="case-teaching-bazi-naming"'),
        ("what-is-bazi", 'id="case-teaching-bazi-plate"'),
        ("name-auspicious-analysis", 'id="case-wuge-compare"'),
        ("what-is-liunian", 'id="case-liunian-dayun"'),
        ("bazi-liunian", 'id="case-liunian-reading"'),
        ("name-stroke-count", 'id="kangxi-sources"'),
        ("five-elements-basics", 'id="case-wuxing-reading"'),
        ("2026-year-end-guide", 'id="official-sources-2026"'),
        ("2027-dingwei-year-guide", 'id="official-sources-2027"'),
    ):
        html = (ROOT / "site" / "knowledge" / f"{slug}.html").read_text(encoding="utf-8")
        if marker not in html:
            fail(f"review marker missing in {slug}: {marker}")
        else:
            ok(f"review marker {slug}")

    if warnings:
        print(f"\nWARNINGS {len(warnings)}")
        for w in warnings:
            print(" -", w)
    if errors:
        print(f"\nFAIL {len(errors)}")
        for e in errors:
            print(" -", e)
        return 1
    print("\nPASS all Phase 2A acceptance checks")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
