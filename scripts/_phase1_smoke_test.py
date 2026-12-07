#!/usr/bin/env python3
"""Phase 1 smoke checks (local filesystem)."""
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://mingxu.mingxu.workers.dev"
errors: list[str] = []
oks: list[str] = []


def ok(m: str) -> None:
    oks.append(m)
    print("OK ", m)


def fail(m: str) -> None:
    errors.append(m)
    print("FAIL", m)


def main() -> int:
    guides = list((ROOT / "site" / "guides").glob("*.html"))
    guide_articles = [p for p in guides if p.name != "index.html"]
    # Audit: 8 article pages + guides/index.html (= 9 guides pages)
    if len(guide_articles) >= 8:
        ok(f"guides articles >=8 ({len(guide_articles)}) + index")
    else:
        fail(f"guides articles expected >=8 got {len(guide_articles)}")

    for name in ("how-to-choose.html", "naming-methods.html", "preferred-chars.html"):
        for side in ("site", "docs"):
            p = ROOT / side / "guides" / name
            (ok if p.exists() else fail)(f"{side}/guides/{name}")

    dailies = sorted((ROOT / "site" / "daily").glob("????????.html"), reverse=True)[:3]
    if len(dailies) < 3:
        fail("need >=3 daily history pages")
    for p in dailies:
        for side in ("site", "docs"):
            q = ROOT / side / "daily" / p.name
            (ok if q.exists() else fail)(f"{side}/daily/{p.name}")
            if q.exists():
                t = q.read_text(encoding="utf-8", errors="replace")
                c = re.search(r'rel="canonical"\s+href="([^"]+)"', t)
                if c and c.group(1).startswith(BASE):
                    ok(f"canonical {side}/daily/{p.name}")
                else:
                    fail(f"canonical bad {side}/daily/{p.name}: {c.group(1) if c else None}")

    pages = [
        "index.html",
        "newborn.html",
        "rename.html",
        "liunian.html",
        "works.html",
        "contact.html",
        "daily.html",
        "knowledge/index.html",
        "names/index.html",
        "tools/index.html",
        "404.html",
        "sitemap.html",
    ]
    for rel in pages:
        for side in ("site", "docs"):
            p = ROOT / side / rel
            if not p.exists():
                fail(f"missing {side}/{rel}")
                continue
            t = p.read_text(encoding="utf-8", errors="replace")
            if "id=\"site-header\"" not in t and "site-header" not in t and rel != "404.html":
                # 404 also has header
                pass
            c = re.search(r'rel="canonical"\s+href="([^"]+)"', t)
            r = re.search(r'name="robots"\s+content="([^"]+)"', t)
            if not c or not c.group(1).startswith(BASE):
                fail(f"canonical {side}/{rel}")
            else:
                ok(f"canonical {side}/{rel}")
            if rel == "404.html":
                if r and "noindex" in r.group(1):
                    ok(f"404 noindex {side}")
                else:
                    fail(f"404 should noindex {side}: {r.group(1) if r else None}")
            else:
                if r and "noindex" in r.group(1):
                    fail(f"unexpected noindex {side}/{rel}")
                elif not r:
                    fail(f"missing robots {side}/{rel}")
                else:
                    ok(f"indexable {side}/{rel}")
            # no horizontal overflow helpers present is N/A locally; check explore/services
            if rel == "index.html":
                for needle in ("id=\"explore\"", "id=\"services\"", "knowledge/index.html", "names/index.html", "tools/index.html"):
                    (ok if needle in t else fail)(f"index has {needle}")
            if "line.me" in t or rel in ("contact.html", "index.html"):
                pass

    # contact LINE
    contact = (ROOT / "site" / "contact.html").read_text(encoding="utf-8", errors="replace")
    (ok if "line.me" in contact or "@187xckjb" in contact else fail)("contact LINE CTA")

    # nav has 8 items + services dropdown
    layout = (ROOT / "site" / "js" / "layout.js").read_text(encoding="utf-8", errors="replace")
    for label in ("首頁", "姓名學知識", "名字寓意", "命名工具", "每日吉祥", "命名案例", "關於名序", "聯絡我們"):
        (ok if label in layout else fail)(f"nav label {label}")
    (ok if "navServicesSub" in layout else fail)("services dropdown")

    tc = (ROOT / "site" / "js" / "tracking-config.js").read_text(encoding="utf-8", errors="replace")
    (ok if 'ga4MeasurementId: ""' in tc else fail)("GA4 empty (disabled)")

    # DailyPaperCut still writes site+docs
    dpc = ROOT / "DailyPaperCut"
    pub_refs = []
    for p in dpc.rglob("*.py"):
        t = p.read_text(encoding="utf-8", errors="ignore")
        if "docs" in t and "site" in t:
            pub_refs.append(p.name)
    if pub_refs:
        ok(f"DailyPaperCut still references site/docs ({', '.join(pub_refs[:5])})")
    else:
        fail("could not find DailyPaperCut site/docs publish refs")

    print()
    print(f"PASS {len(oks)}  FAIL {len(errors)}")
    for e in errors:
        print(" -", e)
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
