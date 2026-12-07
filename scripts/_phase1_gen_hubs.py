#!/usr/bin/env python3
"""One-shot Phase 1 hub/404/sitemap generator (site/)."""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
BASE = "https://mingxu.mingxu.workers.dev"
CSS = "1.0.60"
JS = "1.0.60"


def page(
    title: str,
    desc: str,
    path: str,
    body_page: str,
    content: str,
    *,
    robots: str = "index,follow,max-image-preview:large",
    crumbs: list | None = None,
    extra_ld: dict | None = None,
    asset_base: str = "../",
) -> str:
    crumb_ld = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "名序", "item": BASE + "/"},
        ],
    }
    if crumbs:
        for i, c in enumerate(crumbs, start=2):
            crumb_ld["itemListElement"].append(
                {
                    "@type": "ListItem",
                    "position": i,
                    "name": c["name"],
                    "item": BASE + c["path"],
                }
            )
    ld_blocks = [crumb_ld]
    if extra_ld:
        ld_blocks.append(extra_ld)
    ld_html = "\n".join(
        '  <script type="application/ld+json">\n'
        + json.dumps(x, ensure_ascii=False, indent=2)
        + "\n  </script>"
        for x in ld_blocks
    )

    parts = [
        '<nav class="breadcrumb" aria-label="麵包屑">',
        f'<a href="{asset_base}index.html">首頁</a>',
    ]
    if crumbs:
        for c in crumbs[:-1]:
            href = c["path"].lstrip("/")
            parts.append(f' <span class="sep">/</span> <a href="{asset_base}{href}">{c["name"]}</a>')
        parts.append(
            f' <span class="sep">/</span> <span aria-current="page">{crumbs[-1]["name"]}</span>'
        )
    parts.append("</nav>")
    breadcrumb_html = "".join(parts)

    return f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{title}</title>
  <meta name="description" content="{desc}" />
  <meta name="author" content="名序" />
  <meta name="robots" content="{robots}" />
  <link rel="canonical" href="{BASE}{path}" />
  <meta name="theme-color" content="#f7f4ef" />
  <meta property="og:locale" content="zh_TW" />
  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="名序" />
  <meta property="og:title" content="{title}" />
  <meta property="og:description" content="{desc}" />
  <meta property="og:url" content="{BASE}{path}" />
  <meta property="og:image" content="{BASE}/assets/logo.png" />
  <meta name="twitter:card" content="summary" />
  <meta name="twitter:title" content="{title}" />
  <meta name="twitter:description" content="{desc}" />
  <meta name="twitter:image" content="{BASE}/assets/logo.png" />
  <link rel="icon" href="{asset_base}assets/logo.png" type="image/png" />
  <link rel="stylesheet" href="{asset_base}css/site.css?v={CSS}" />
  <script src="{asset_base}js/tracking-config.js?v={JS}"></script>
  <script src="{asset_base}js/tracking.js?v={JS}"></script>
{ld_html}
</head>
<body data-page="{body_page}" data-asset-base="{asset_base}">
  <a class="skip-link" href="#main">跳至主要內容</a>
  <header id="site-header"></header>
  <main id="main">
    <section class="page-hero"><div class="container">
      {breadcrumb_html}
      {content}
    </div></section>
  </main>
  <footer id="site-footer"></footer>
  <script src="{asset_base}js/layout.js?v={JS}"></script>
  <script src="{asset_base}js/site.js?v={JS}"></script>
</body>
</html>
"""


def main() -> None:
    cats = [
        (
            "新生兒命名",
            "從出生資料、用字與音韻談起，協助父母理解命名時可參考的面向。",
            [
                ("如何選擇命名服務", "../guides/how-to-choose.html"),
                ("命名方法概覽", "../guides/naming-methods.html"),
                ("喜用字與用字偏好", "../guides/preferred-chars.html"),
            ],
        ),
        (
            "五行與八字",
            "以傳統命理框架理解五行與出生資訊在命名討論中的角色（文化參考）。",
            [
                ("命名方法概覽", "../guides/naming-methods.html"),
                ("今日宜忌與吉祥日", "../guides/auspicious-days.html"),
            ],
        ),
        (
            "姓名學",
            "介紹常見姓名學關注點與評估面向，協助分辨不同流派的差異。",
            [
                ("命名方法概覽", "../guides/naming-methods.html"),
                ("音韻與讀音", "../guides/phonology.html"),
                ("喜用字與用字偏好", "../guides/preferred-chars.html"),
            ],
        ),
        (
            "成人改名",
            "整理改名常見原因與時機思考，作為是否委託專業改名的參考。",
            [
                ("為什麼想改名", "../guides/rename-reason.html"),
                ("改名時機", "../guides/rename-timing.html"),
            ],
        ),
        (
            "流年命理",
            "從年度節奏與宜忌文化談起，銜接流年分析服務說明。",
            [
                ("今日宜忌與吉祥日", "../guides/auspicious-days.html"),
                ("流年分析服務", "../liunian.html"),
            ],
        ),
        (
            "文字音韻",
            "談名字讀音、音韻協調與字輩等文字層面的實用提醒。",
            [
                ("音韻與讀音", "../guides/phonology.html"),
                ("字輩取名", "../guides/zibei.html"),
            ],
        ),
    ]

    blocks = [
        "<h1>姓名學知識</h1>",
        '<p class="lead">系統整理命名相關知識分類。以下延伸閱讀連至既有 guides 文章原網址，避免重複內容。</p>',
        '<p class="hub-note">本區為知識入口；文章正文仍在 <a href="../guides/index.html">/guides/</a>，舊連結維持有效。</p>',
        '<div class="category-grid">',
    ]
    for title, blurb, links in cats:
        items = "".join(f'<li><a href="{href}">{label}</a></li>' for label, href in links)
        blocks.append(
            f"""<article class="category-card" id="{title}">
      <h3>{title}</h3>
      <p>{blurb}</p>
      <p class="meta">延伸閱讀（原 guides）</p>
      <ul class="related-list">{items}</ul>
    </article>"""
        )
    blocks.append("</div>")
    blocks.append(
        """<div class="service-cta-band">
  <h2>想把知識落到專屬服務？</h2>
  <p>知識庫協助理解方法；正式命名／改名／流年仍由名序專人完成並交付 PDF 報告。</p>
  <div class="service-cta-actions">
    <a class="btn btn-primary" href="../newborn.html">新生兒命名</a>
    <a class="btn btn-outline" href="../rename.html">專業改名</a>
    <a class="btn btn-outline" href="../liunian.html">流年分析</a>
    <a class="btn btn-outline" href="https://line.me/R/ti/p/@187xckjb" target="_blank" rel="noopener noreferrer" data-mx-track="line_add">Line 諮詢</a>
  </div>
</div>"""
    )

    knowledge_dir = SITE / "knowledge"
    knowledge_dir.mkdir(exist_ok=True)
    (knowledge_dir / "index.html").write_text(
        page(
            "姓名學知識｜新生兒命名・五行八字・改名・流年｜名序",
            "名序姓名學知識庫：新生兒命名、五行與八字、姓名學、成人改名、流年命理與文字音韻分類入口，並連結既有命名知識文章。",
            "/knowledge/index.html",
            "knowledge",
            "\n".join(blocks),
            crumbs=[{"name": "姓名學知識", "path": "/knowledge/index.html"}],
            extra_ld={
                "@context": "https://schema.org",
                "@type": "CollectionPage",
                "name": "姓名學知識",
                "url": BASE + "/knowledge/index.html",
                "isPartOf": {"@type": "WebSite", "name": "名序", "url": BASE + "/"},
                "inLanguage": "zh-Hant",
            },
        ),
        encoding="utf-8",
        newline="\n",
    )

    names_content = """
<h1>名字寓意資料庫</h1>
<p class="lead">規劃中的常用漢字寓意查詢：注音、筆畫、字義與命名使用參考。</p>
<p class="hub-note">Phase 1 先提供入口與說明。完整字頁與搜篩選將於後續階段上線；目前可先閱讀 <a href="../guides/preferred-chars.html">喜用字與用字偏好</a>、<a href="../guides/phonology.html">音韻與讀音</a>。</p>
<div class="category-grid">
  <article class="category-card"><h3>即將提供</h3><p>關鍵字搜尋、部首／筆畫／注音篩選、相關字推薦與可追溯來源的字義資料。</p></article>
  <article class="category-card"><h3>現可延伸閱讀</h3><ul class="related-list">
    <li><a href="../guides/preferred-chars.html">喜用字與用字偏好</a></li>
    <li><a href="../guides/phonology.html">音韻與讀音</a></li>
    <li><a href="../guides/zibei.html">字輩取名</a></li>
  </ul></article>
</div>
<div class="service-cta-band"><h2>需要專屬命名建議？</h2>
<p>字義資料庫協助理解單字；完整姓名方案請見名序服務。</p>
<div class="service-cta-actions">
<a class="btn btn-primary" href="../newborn.html">新生兒命名</a>
<a class="btn btn-outline" href="../rename.html">專業改名</a>
<a class="btn btn-outline" href="https://line.me/R/ti/p/@187xckjb" target="_blank" rel="noopener noreferrer" data-mx-track="line_add">Line 諮詢</a>
</div></div>
"""
    names_dir = SITE / "names"
    names_dir.mkdir(exist_ok=True)
    (names_dir / "index.html").write_text(
        page(
            "名字寓意資料庫｜常用漢字字義與命名參考｜名序",
            "名序名字寓意資料庫入口：規劃常用命名漢字的字義、注音、筆畫與命名使用參考，並連結既有用字與音韻文章。",
            "/names/index.html",
            "names",
            names_content,
            crumbs=[{"name": "名字寓意", "path": "/names/index.html"}],
            extra_ld={
                "@context": "https://schema.org",
                "@type": "CollectionPage",
                "name": "名字寓意資料庫",
                "url": BASE + "/names/index.html",
                "inLanguage": "zh-Hant",
            },
        ),
        encoding="utf-8",
        newline="\n",
    )

    tools_content = """
<h1>命名小工具</h1>
<p class="lead">規劃於瀏覽器本機運行的輔助工具：字義查詢、筆畫、音韻檢查與五格說明計算。</p>
<p class="hub-note">工具尚未開放計算功能（Phase 4）。結果僅供文化參考，不構成正式命理診斷，也不連接內部命名引擎。</p>
<div class="category-grid">
  <article class="category-card"><h3>名字字義查詢</h3><p>連結字義資料庫，查常用字的寓意與使用提醒。</p></article>
  <article class="category-card"><h3>姓名筆畫查詢</h3><p>標明筆畫標準後提供查詢說明。</p></article>
  <article class="category-card"><h3>姓名音韻檢查</h3><p>協助檢視讀音流暢度；諧音判斷需人工確認。</p></article>
  <article class="category-card"><h3>姓名五格計算</h3><p>公開計算規則與複姓處理說明後提供本機計算。</p></article>
</div>
<div class="service-cta-band"><h2>需要完整專業報告？</h2>
<p>小工具無法取代專屬命盤與姓名分析。歡迎透過服務頁或 Line 諮詢。</p>
<div class="service-cta-actions">
<a class="btn btn-primary" href="../index.html#services">查看三大服務</a>
<a class="btn btn-outline" href="https://line.me/R/ti/p/@187xckjb" target="_blank" rel="noopener noreferrer" data-mx-track="line_add">Line 諮詢</a>
</div></div>
"""
    tools_dir = SITE / "tools"
    tools_dir.mkdir(exist_ok=True)
    (tools_dir / "index.html").write_text(
        page(
            "命名小工具｜字義・筆畫・音韻・五格說明｜名序",
            "名序命名小工具入口：規劃字義查詢、筆畫、音韻檢查與五格計算說明。本機運算、不上傳個資，結果僅供文化參考。",
            "/tools/index.html",
            "tools",
            tools_content,
            crumbs=[{"name": "命名工具", "path": "/tools/index.html"}],
            extra_ld={
                "@context": "https://schema.org",
                "@type": "CollectionPage",
                "name": "命名小工具",
                "url": BASE + "/tools/index.html",
                "inLanguage": "zh-Hant",
            },
        ),
        encoding="utf-8",
        newline="\n",
    )

    (SITE / "404.html").write_text(
        page(
            "找不到頁面｜名序",
            "您要找的頁面不存在或已移動。請回到名序首頁，或透過導覽前往服務、每日吉祥與知識內容。",
            "/404.html",
            "404",
            """<h1>找不到這個頁面</h1>
  <p class="lead">連結可能已變更，或網址輸入有誤。</p>
  <p class="hub-note">您仍可使用下方入口繼續瀏覽名序網站。</p>
  <div class="service-cta-actions" style="margin-bottom:1.5rem">
    <a class="btn btn-primary" href="index.html">回首頁</a>
    <a class="btn btn-outline" href="daily.html">每日吉祥</a>
    <a class="btn btn-outline" href="knowledge/index.html">姓名學知識</a>
    <a class="btn btn-outline" href="contact.html">聯絡我們</a>
  </div>""",
            robots="noindex,follow",
            crumbs=[{"name": "找不到頁面", "path": "/404.html"}],
            asset_base="",
        ),
        encoding="utf-8",
        newline="\n",
    )

    (SITE / "sitemap.html").write_text(
        page(
            "網站地圖｜名序",
            "名序網站地圖：服務頁、知識庫、名字寓意、命名工具、每日吉祥與聯絡入口一覽。",
            "/sitemap.html",
            "sitemap",
            """
<h1>網站地圖</h1>
<p class="lead">名序主要公開頁面一覽，方便人工瀏覽與內部連結檢查。</p>
<div class="sitemap-columns">
  <div><h2>服務與品牌</h2><ul>
    <li><a href="index.html">首頁</a></li>
    <li><a href="newborn.html">新生兒命名</a></li>
    <li><a href="rename.html">專業改名</a></li>
    <li><a href="liunian.html">流年分析</a></li>
    <li><a href="about.html">關於名序</a></li>
    <li><a href="works.html">命名案例</a></li>
    <li><a href="faq.html">常見問題</a></li>
    <li><a href="contact.html">聯絡我們</a></li>
    <li><a href="privacy.html">隱私權政策</a></li>
  </ul></div>
  <div><h2>知識・字義・工具</h2><ul>
    <li><a href="knowledge/index.html">姓名學知識</a></li>
    <li><a href="names/index.html">名字寓意</a></li>
    <li><a href="tools/index.html">命名工具</a></li>
    <li><a href="guides/index.html">命名知識（guides）</a></li>
    <li><a href="daily.html">每日吉祥</a></li>
  </ul></div>
</div>
<p class="hub-note" style="margin-top:1.5rem">逐日吉祥頁請見 <a href="daily.html">每日吉祥彙整</a>；本頁不逐一列出全部歷史日期以免過長。</p>
""",
            crumbs=[{"name": "網站地圖", "path": "/sitemap.html"}],
            asset_base="",
        ),
        encoding="utf-8",
        newline="\n",
    )
    print("OK hubs 404 sitemap")


if __name__ == "__main__":
    main()
