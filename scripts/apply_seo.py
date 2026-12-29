#!/usr/bin/env python3
"""Apply SEO meta + JSON-LD to site HTML pages (site/ and docs/)."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://mingxu.mingxu.workers.dev"
OG_IMAGE = f"{BASE}/assets/logo.png"
CSS_VER = "1.0.60"

PAGES = {
    "index.html": {
        "title": "名序｜台灣新生兒命名・專業改名・流年分析",
        "description": "名序提供台灣新生兒命名、專業改名與流年分析。結合命理、五行、音韻與字義，為每個名字寫下值得珍藏的故事。以命為本，以字成名。",
        "keywords": "名序,取名,新生兒命名,寶寶取名,專業改名,姓名學,八字取名,流年分析,台灣取名,命名服務",
        "path": "/",
        "og_type": "website",
    },
    "about.html": {
        "title": "關於名序｜命名服務理念・方法與價值觀",
        "description": "認識名序命名服務：一名一序，一生一願。說明品牌理念、綜合評估方法與真實案例入口，協助你了解是否適合委託。",
        "keywords": "名序,名序命名服務,關於名序,取名服務,品牌故事,命名心得",
        "path": "/about.html",
        "og_type": "website",
    },
    "newborn.html": {
        "title": "台灣新生兒命名推薦｜寶寶取名八字五行・費用說明｜名序",
        "description": "台灣新生兒命名推薦：名序依出生時刻做八字五行、音韻與字義綜合評估，提供 5 組候選與 PDF 報告。說明所需資料、流程與 NT$1,980 方案內容。",
        "keywords": "台灣新生兒命名推薦,寶寶取名,八字五行,嬰兒取名,新生兒命名多少錢,姓名學,名序",
        "path": "/newborn.html",
        "og_type": "article",
    },
    "rename.html": {
        "title": "專業改名流程台灣｜成人改名分析與建議｜名序",
        "description": "專業改名流程（台灣）：名序分析原姓名，依命理、音韻、字義與個人期待探索新名，含前後比較、改名理由整理與 PDF 報告。NT$2,880。",
        "keywords": "專業改名流程台灣,成人改名,改名理由,改名時機,姓名分析,名序",
        "path": "/rename.html",
        "og_type": "article",
    },
    "liunian.html": {
        "title": "流年分析是什麼｜未來十年八字流年參考｜名序",
        "description": "流年分析是什麼？名序以八字、姓名學與生肖框架，提供年度節奏與提醒；可依年數選擇方案，含未來十年流年分析選項。不是預言，而是多一個理解自己的角度。",
        "keywords": "流年分析是什麼,未來十年流年分析,八字流年,流年運勢,姓名學,名序",
        "path": "/liunian.html",
        "og_type": "article",
    },
    "works.html": {
        "title": "新生兒命名真實案例・成人改名案例｜名序",
        "description": "名序真實案例：新生兒命名、成人改名與流年分析字卡，去識別化公開生日、地區、姓氏與意象，作為選擇命名服務的參考。",
        "keywords": "新生兒命名真實案例,成人改名案例,命名案例,流年案例,名序",
        "path": "/works.html",
        "og_type": "website",
    },
    "faq.html": {
        "title": "常見問題｜寶寶取名資料・命名報告・費用｜名序",
        "description": "名序常見問題：寶寶取名要準備什麼資料、命名流程、候選數量、命名報告怎麼看、新生兒命名與改名費用，以及命理服務定位說明。",
        "keywords": "寶寶取名要準備什麼資料,命名報告,命名流程,新生兒命名費用,名序FAQ",
        "path": "/faq.html",
        "og_type": "website",
    },
    "contact.html": {
        "title": "聯絡名序｜Line 諮詢・電子信箱",
        "description": "聯絡名序：透過 Line 官方帳號 @187xckjb 或電子信箱 nameshootingmingxu@gmail.com 一對一諮詢命名與改名服務。",
        "keywords": "聯絡名序,命名諮詢,Line取名,名序客服",
        "path": "/contact.html",
        "og_type": "website",
    },
    "daily.html": {
        "title": "每日吉祥｜宜忌與剪紙日曆｜名序",
        "description": "名序每日吉祥：宜忌提醒與剪紙日曆，依日期閱讀今日與歷史內容，作為生活節奏參考。",
        "keywords": "每日吉祥,宜忌,剪紙,名序日曆",
        "path": "/daily.html",
        "og_type": "website",
    },
    "privacy.html": {
        "title": "隱私權政策｜名序",
        "description": "名序隱私權政策：說明網站與諮詢過程中個人資料的蒐集、使用與保護方式。",
        "keywords": "隱私權政策,名序",
        "path": "/privacy.html",
        "og_type": "website",
    },
    "guides/index.html": {
        "title": "命名知識｜怎麼選服務・八字五格・字輩｜名序",
        "description": "名序命名知識文章索引：如何選擇命名服務、命名方法、八字與五格、字輩與喜用字等實用說明。",
        "keywords": "命名知識,姓名學文章,八字五格,名序guides",
        "path": "/guides/index.html",
        "og_type": "website",
    },
    "knowledge/index.html": {
        "title": "姓名學知識｜新生兒命名・五行八字・改名・流年｜名序",
        "description": "名序姓名學知識庫：新生兒命名、五行與八字、姓名學、成人改名、流年命理與文字音韻分類入口，並連結既有命名知識文章。",
        "keywords": "姓名學知識,新生兒命名知識,五行八字,成人改名,流年命理,文字音韻,名序",
        "path": "/knowledge/index.html",
        "og_type": "website",
    },
    "names/index.html": {
        "title": "名字寓意｜常用漢字寓意資料庫入口｜名序",
        "description": "名序名字寓意資料庫入口：之後將提供常用漢字字義、音韻與命名參考；本頁為 Phase 1 入口，不含重複文章內容。",
        "keywords": "名字寓意,漢字寓意,取名字義,名序",
        "path": "/names/index.html",
        "og_type": "website",
    },
    "tools/index.html": {
        "title": "命名工具｜字義・筆畫・音韻・五格說明｜名序",
        "description": "名序命名工具入口：字義、筆畫、音韻與五格說明工具規劃中；本機運算、不上傳個資。先從知識與服務了解命名。",
        "keywords": "命名工具,字義查詢,筆畫,音韻,五格,名序",
        "path": "/tools/index.html",
        "og_type": "website",
    },
    "sitemap.html": {
        "title": "網站地圖｜名序",
        "description": "名序網站地圖：服務、知識、每日吉祥、案例與聯絡頁面索引，方便瀏覽全站結構。",
        "keywords": "網站地圖,名序sitemap",
        "path": "/sitemap.html",
        "og_type": "website",
    },
    "404.html": {
        "title": "找不到頁面｜名序",
        "description": "您所尋找的頁面不存在或已移動。請返回名序首頁、知識庫或聯絡我們。",
        "keywords": "404,名序",
        "path": "/404.html",
        "og_type": "website",
        "robots": "noindex,follow",
    },
}

ORG_LD = {
    "@context": "https://schema.org",
    "@type": "ProfessionalService",
    "name": "名序",
    "alternateName": ["Mingxu", "namingShooting"],
    "url": f"{BASE}/",
    "logo": OG_IMAGE,
    "image": OG_IMAGE,
    "description": "台灣新生兒命名、專業改名與流年分析服務。以命為本，以字成名。",
    "email": "nameshootingmingxu@gmail.com",
    "areaServed": {"@type": "Country", "name": "Taiwan"},
    "availableLanguage": ["zh-Hant", "zh-TW"],
    "sameAs": ["https://line.me/R/ti/p/@187xckjb"],
    "contactPoint": {
        "@type": "ContactPoint",
        "contactType": "customer service",
        "email": "nameshootingmingxu@gmail.com",
        "availableLanguage": ["zh-TW"],
        "hoursAvailable": {
            "@type": "OpeningHoursSpecification",
            "dayOfWeek": [
                "Monday",
                "Tuesday",
                "Wednesday",
                "Thursday",
                "Friday",
            ],
            "opens": "09:00",
            "closes": "17:30",
        },
    },
    "hasOfferCatalog": {
        "@type": "OfferCatalog",
        "name": "名序服務",
        "itemListElement": [
            {
                "@type": "Offer",
                "itemOffered": {
                    "@type": "Service",
                    "name": "新生兒命名",
                    "url": f"{BASE}/newborn.html",
                },
            },
            {
                "@type": "Offer",
                "itemOffered": {
                    "@type": "Service",
                    "name": "專業改名",
                    "url": f"{BASE}/rename.html",
                },
            },
            {
                "@type": "Offer",
                "itemOffered": {
                    "@type": "Service",
                    "name": "流年分析",
                    "url": f"{BASE}/liunian.html",
                },
            },
        ],
    },
}

WEBSITE_LD = {
    "@context": "https://schema.org",
    "@type": "WebSite",
    "name": "名序",
    "url": f"{BASE}/",
    "inLanguage": "zh-Hant",
    "publisher": {"@type": "Organization", "name": "名序", "url": f"{BASE}/"},
}

FAQ_ITEMS = [
    ("名序的命名流程是什麼？", "命理分析 → 多維尋名 → 候選篩選 → 專業甄選 → 名字成章。由名序團隊依此五步完成，全程專人把關。"),
    ("購買流程是什麼？", "選擇服務 → 提供資料（官方 Line）→ 確認匯款 → 命理與姓名分析 → 提供候選姓名與命名解析、故事 → 完成交付。"),
    ("名序提供哪些服務？", "新生兒命名、專業改名、流年分析，以及命名故事等完整內容產出。詳情請透過 Line 官方了解更多。"),
    ("需要提供哪些資料？", "性別、出生日期時間、出生地、姓氏；改名需原姓名；可選填父母姓名、字輩、喜歡或避開的字。"),
    ("會提供多少組候選名字？", "提供 5 組命名解析完整內容。"),
    ("如果不喜歡候選名字怎麼辦？", "可透過 Line 官方討論報價。"),
    ("流年分析可以看幾年？", "可透過 Line 官方討論報價。"),
    ("服務費用如何計算？", "請透過 Line 官方了解更多。"),
    ("名序是算命嗎？會保證改運嗎？", "名序提供文化命理參考與命名設計，不宣稱保證改運、發財或健康。我們強調理解、選擇、祝福與紀念。"),
]

SERVICE_PAGES = {
    "newborn.html": ("新生兒命名", "依出生時刻與命理為孩子尋找承載祝福與意義的名字。"),
    "rename.html": ("專業改名", "理解原姓名，探索新可能，在尊重與期許之間找到屬於自己的名字。"),
    "liunian.html": ("流年分析", "以八字與姓名學框架提供年度節奏參考，協助理解當下。"),
}


def dumps_ld(obj: object) -> str:
    return json.dumps(obj, ensure_ascii=False, indent=2)


def page_json_ld(filename: str, meta: dict) -> list[dict]:
    url = BASE + meta["path"]
    blocks: list[dict] = []
    if filename == "index.html":
        blocks.append(ORG_LD)
        blocks.append(WEBSITE_LD)
    elif filename == "faq.html":
        blocks.append(
            {
                "@context": "https://schema.org",
                "@type": "FAQPage",
                "mainEntity": [
                    {
                        "@type": "Question",
                        "name": q,
                        "acceptedAnswer": {"@type": "Answer", "text": a},
                    }
                    for q, a in FAQ_ITEMS
                ],
            }
        )
    elif filename in SERVICE_PAGES:
        name, desc = SERVICE_PAGES[filename]
        blocks.append(
            {
                "@context": "https://schema.org",
                "@type": "Service",
                "name": name,
                "description": desc,
                "url": url,
                "provider": {"@type": "Organization", "name": "名序", "url": f"{BASE}/"},
                "areaServed": "TW",
            }
        )
    elif filename == "contact.html":
        blocks.append(
            {
                "@context": "https://schema.org",
                "@type": "ContactPage",
                "name": "聯絡名序",
                "url": url,
                "mainEntity": ORG_LD,
            }
        )
    elif filename in (
        "knowledge/index.html",
        "names/index.html",
        "tools/index.html",
        "guides/index.html",
        "daily.html",
        "works.html",
        "sitemap.html",
    ):
        blocks.append(
            {
                "@context": "https://schema.org",
                "@type": "CollectionPage",
                "name": meta["title"].split("｜")[0],
                "url": url,
                "description": meta["description"],
                "isPartOf": {"@type": "WebSite", "name": "名序", "url": f"{BASE}/"},
                "inLanguage": "zh-Hant",
            }
        )

    if filename != "index.html":
        name_map = {
            "about.html": "關於名序",
            "newborn.html": "新生兒命名",
            "rename.html": "專業改名",
            "liunian.html": "流年分析",
            "works.html": "真實案例",
            "faq.html": "常見問題",
            "contact.html": "聯絡方式",
            "daily.html": "每日吉祥",
            "privacy.html": "隱私權政策",
            "guides/index.html": "命名知識",
            "knowledge/index.html": "姓名學知識",
            "names/index.html": "名字寓意",
            "tools/index.html": "命名工具",
            "sitemap.html": "網站地圖",
            "404.html": "找不到頁面",
        }
        blocks.append(
            {
                "@context": "https://schema.org",
                "@type": "BreadcrumbList",
                "itemListElement": [
                    {
                        "@type": "ListItem",
                        "position": 1,
                        "name": "名序",
                        "item": f"{BASE}/",
                    },
                    {
                        "@type": "ListItem",
                        "position": 2,
                        "name": name_map.get(filename, meta["title"]),
                        "item": url,
                    },
                ],
            }
        )
    return blocks


def asset_prefix(filename: str) -> str:
    depth = filename.count("/")
    return "../" * depth if depth else ""


def build_head(filename: str, meta: dict) -> str:
    url = BASE + meta["path"]
    prefix = asset_prefix(filename)
    robots = meta.get("robots", "index,follow,max-image-preview:large")
    googlebot = "noindex,follow" if "noindex" in robots else "index,follow"
    ld_scripts = "\n".join(
        f'  <script type="application/ld+json">\n{dumps_ld(block)}\n  </script>'
        for block in page_json_ld(filename, meta)
    )
    return f"""<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{meta['title']}</title>
  <meta name="description" content="{meta['description']}" />
  <meta name="keywords" content="{meta['keywords']}" />
  <meta name="author" content="名序" />
  <meta name="robots" content="{robots}" />
  <meta name="googlebot" content="{googlebot}" />
  <link rel="canonical" href="{url}" />
  <meta name="theme-color" content="#f7f4ef" />
  <meta http-equiv="X-UA-Compatible" content="IE=edge" />
  <meta property="og:locale" content="zh_TW" />
  <meta property="og:type" content="{meta['og_type']}" />
  <meta property="og:site_name" content="名序" />
  <meta property="og:title" content="{meta['title']}" />
  <meta property="og:description" content="{meta['description']}" />
  <meta property="og:url" content="{url}" />
  <meta property="og:image" content="{OG_IMAGE}" />
  <meta property="og:image:alt" content="名序 Logo" />
  <meta name="twitter:card" content="summary" />
  <meta name="twitter:title" content="{meta['title']}" />
  <meta name="twitter:description" content="{meta['description']}" />
  <meta name="twitter:image" content="{OG_IMAGE}" />
  <link rel="icon" href="{prefix}assets/logo.png" type="image/png" />
  <link rel="apple-touch-icon" href="{prefix}assets/logo.png" />
  <link rel="stylesheet" href="{prefix}css/site.css?v={CSS_VER}" />
  <script src="{prefix}js/tracking-config.js?v={CSS_VER}"></script>
  <script src="{prefix}js/tracking.js?v={CSS_VER}"></script>
{ld_scripts}
</head>"""


def patch_html(path: Path, filename: str, meta: dict) -> None:
    text = path.read_text(encoding="utf-8")
    new_head = build_head(filename, meta)
    updated, n = re.subn(r"<head>.*?</head>", new_head, text, count=1, flags=re.S)
    if n != 1:
        raise SystemExit(f"Could not replace <head> in {path}")
    # bump layout/js cache bust if present
    updated = re.sub(
        r"(css/site\.css|js/(?:layout|site|wordcloud|tracking-config|tracking)\.js)\?v=[\d.]+",
        rf"\1?v={CSS_VER}",
        updated,
    )
    path.write_text(updated, encoding="utf-8", newline="\n")
    print(f"updated {path.relative_to(ROOT)}")


def write_sitemap(folder: Path) -> None:
    """Merge core pages + existing daily URLs so history is never dropped."""
    entries = [
        "/",
        "/about.html",
        "/newborn.html",
        "/rename.html",
        "/liunian.html",
        "/works.html",
        "/faq.html",
        "/privacy.html",
        "/contact.html",
        "/daily.html",
        "/guides/index.html",
        "/knowledge/index.html",
        "/names/index.html",
        "/tools/index.html",
        "/sitemap.html",
    ]
    existing = folder / "sitemap.xml"
    daily: list[str] = []
    if existing.exists():
        for m in re.findall(r"<loc>(https://mingxu\.mingxu\.workers\.dev/daily/\d{8}\.html)</loc>", existing.read_text(encoding="utf-8", errors="replace")):
            path = m.replace(BASE, "")
            if path not in daily:
                daily.append(path)
    # also discover from folder
    daily_dir = folder / "daily"
    if daily_dir.is_dir():
        for p in sorted(daily_dir.glob("????????.html"), reverse=True):
            path = f"/daily/{p.name}"
            if path not in daily:
                daily.append(path)
    swing: list[str] = []
    if (folder / "swing.html").exists():
        swing.append("/swing.html")
    if existing.exists():
        for m in re.findall(r"<loc>(https://mingxu\.mingxu\.workers\.dev/swing/\d{8}\.html)</loc>", existing.read_text(encoding="utf-8", errors="replace")):
            path = m.replace(BASE, "")
            if path not in swing:
                swing.append(path)
    swing_dir = folder / "swing"
    if swing_dir.is_dir():
        for p in sorted(swing_dir.glob("????????.html"), reverse=True):
            path = f"/swing/{p.name}"
            if path not in swing:
                swing.append(path)
    knowledge_articles: list[str] = []
    knowledge_dir = folder / "knowledge"
    if knowledge_dir.is_dir():
        for p in sorted(knowledge_dir.glob("*.html")):
            if p.name == "index.html":
                continue
            path = f"/knowledge/{p.name}"
            if path not in knowledge_articles and path not in entries:
                knowledge_articles.append(path)
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
        "",
    ]
    for path in entries + knowledge_articles + daily + swing:
        lines.append("  <url>")
        lines.append(f"    <loc>{BASE}{path}</loc>")
        lines.append("  </url>")
        lines.append("")
    lines.append("</urlset>")
    lines.append("")
    (folder / "sitemap.xml").write_text("\n".join(lines), encoding="utf-8", newline="\n")
    print(
        f"updated {folder.relative_to(ROOT)}/sitemap.xml "
        f"({len(entries)+len(knowledge_articles)+len(daily)+len(swing)} urls)"
    )


def write_robots(folder: Path) -> None:
    text = f"""User-agent: *
Allow: /
Disallow: /xmas-okinawa-gift.html
Disallow: /WEBSITE_AUDIT.md
Disallow: /WEBSITE_ARCHITECTURE.md
Disallow: /WEBSITE_CHANGELOG.md
Disallow: /WEBSITE_TEST_REPORT.md
Disallow: /SEO_KEYWORD_MAP.md

Sitemap: {BASE}/sitemap.xml
"""
    (folder / "robots.txt").write_text(text, encoding="utf-8", newline="\n")
    print(f"updated {folder.relative_to(ROOT)}/robots.txt")


def main() -> None:
    for folder_name in ("site", "docs"):
        folder = ROOT / folder_name
        for filename, meta in PAGES.items():
            patch_html(folder / filename, filename, meta)
        write_sitemap(folder)
        write_robots(folder)


if __name__ == "__main__":
    main()
