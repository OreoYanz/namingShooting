#!/usr/bin/env python3
"""Generate Phase 2A knowledge articles into site/ and docs/, update hub + index doc."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(Path(__file__).resolve().parent))

from articles_01_10 import ARTICLES as A1  # noqa: E402
from articles_11_20 import ARTICLES as A2  # noqa: E402
from articles_annual import ANNUAL_ARTICLES  # noqa: E402
from enhancements_review_fix import apply_review  # noqa: E402
from enhancements_round2 import apply_round2, merge_round2_meta  # noqa: E402
from expansions import apply_extra  # noqa: E402
from render import CSS_VER, render_article  # noqa: E402

EVERGREEN = A1 + A2
ANNUAL = ANNUAL_ARTICLES
ALL_ARTICLES = EVERGREEN + ANNUAL
BASE = "https://mingxu.mingxu.workers.dev"


def prepare(a: dict) -> dict:
    b = merge_round2_meta(a)
    body = apply_extra(a["slug"], a.get("body", ""))
    body = apply_round2(a["slug"], body)
    b["body"] = apply_review(a["slug"], body)
    return b


def write_articles(articles: list[dict]) -> list[dict]:
    prepared = [prepare(a) for a in articles]
    for side in ("site", "docs"):
        out_dir = ROOT / side / "knowledge"
        out_dir.mkdir(parents=True, exist_ok=True)
        for a in prepared:
            html = render_article(a)
            path = out_dir / f"{a['slug']}.html"
            path.write_text(html, encoding="utf-8", newline="\n")
            print(f"wrote {path.relative_to(ROOT)}")
    return prepared


def update_knowledge_index(evergreen: list[dict], annual: list[dict]) -> None:
    cats = [
        (
            "新生兒命名",
            "從出生資料、用字與音韻談起，協助父母理解命名時可參考的面向。",
            [
                ("../guides/how-to-choose.html", "如何選擇命名服務"),
                ("../guides/naming-methods.html", "命名方法概覽"),
                ("../guides/preferred-chars.html", "喜用字與用字偏好"),
            ],
        ),
        (
            "五行與八字",
            "以傳統命理框架理解五行與出生資訊在命名討論中的角色（文化參考）。",
            [
                ("../guides/naming-methods.html", "命名方法概覽"),
                ("../guides/auspicious-days.html", "今日宜忌與吉祥日"),
            ],
        ),
        (
            "姓名學",
            "介紹常見姓名學關注點與評估面向，協助分辨不同流派的差異。",
            [
                ("../guides/naming-methods.html", "命名方法概覽"),
                ("../guides/phonology.html", "音韻與讀音"),
                ("../guides/preferred-chars.html", "喜用字與用字偏好"),
            ],
        ),
        (
            "成人改名",
            "整理改名常見原因與時機思考，作為是否委託專業改名的參考。",
            [
                ("../guides/rename-reason.html", "為什麼想改名"),
                ("../guides/rename-timing.html", "改名時機"),
            ],
        ),
        (
            "流年命理",
            "從年度節奏與宜忌文化談起，銜接流年分析服務說明。",
            [
                ("../guides/auspicious-days.html", "今日宜忌與吉祥日"),
                ("../liunian.html", "流年分析服務"),
            ],
        ),
        (
            "文字音韻",
            "談名字讀音、音韻協調與字輩等文字層面的實用提醒。",
            [
                ("../guides/phonology.html", "音韻與讀音"),
                ("../guides/zibei.html", "字輩取名"),
            ],
        ),
    ]
    by_cat: dict[str, list[dict]] = {}
    for a in evergreen:
        by_cat.setdefault(a["category"], []).append(a)

    cards = []
    # Annual specials first as dedicated card
    annual_lis = "".join(
        f'<li><a href="{a["slug"]}.html">{a["h1"]}</a></li>' for a in annual
    )
    cards.append(
        f'''<article class="category-card" id="年度專題">
      <h3>年度專題 <span class="meta">（時效內容，與常青文分開）</span></h3>
      <p>歲末整理與隔年干支／生肖文化指南。舊年度文章保留作歷史知識，不以新文覆蓋。</p>
      <p class="meta">本期專題</p>
      <ul class="related-list">{annual_lis}</ul>
      <p class="meta">相關常青文</p>
      <ul class="related-list">
        <li><a href="what-is-liunian.html">流年是什麼？</a></li>
        <li><a href="yearly-liunian-need.html">每年都需要看流年嗎？</a></li>
        <li><a href="../liunian.html">流年分析服務</a></li>
      </ul>
    </article>'''
    )

    for cat, desc, guides in cats:
        items = by_cat.get(cat, [])
        art_lis = "".join(
            f'<li><a href="{a["slug"]}.html">{a["h1"]}</a></li>' for a in items
        )
        guide_lis = "".join(f'<li><a href="{h}">{t}</a></li>' for h, t in guides)
        cards.append(
            f'''<article class="category-card" id="{cat}">
      <h3>{cat}</h3>
      <p>{desc}</p>
      <p class="meta">常青文章（Phase 2A）</p>
      <ul class="related-list">{art_lis}</ul>
      <p class="meta">延伸閱讀（原 guides，網址不變）</p>
      <ul class="related-list">{guide_lis}</ul>
    </article>'''
        )

    body_main = f"""      <nav class="breadcrumb" aria-label="麵包屑"><a href="../index.html">首頁</a> <span class="sep">/</span> <span aria-current="page">姓名學知識</span></nav>
      <h1>姓名學知識</h1>
<p class="lead">系統整理命名相關知識：年度專題、六大常青分類、原有 guides 延伸閱讀。舊 guides 網址維持有效。</p>
<p class="hub-note">本區為知識入口；原 <a href="../guides/index.html">/guides/</a> 文章完整保留。年度專題具時效性，與常青文分開列出。</p>
<div class="category-grid">
{"".join(cards)}
</div>
<div class="service-cta-band">
  <h2>想把知識落到專屬服務？</h2>
  <p>知識庫協助理解方法；正式命名／改名／流年仍由名序專人完成並交付 PDF 報告。</p>
  <div class="service-cta-actions">
    <a class="btn btn-primary" href="../newborn.html">新生兒命名</a>
    <a class="btn btn-outline" href="../rename.html">專業改名</a>
    <a class="btn btn-outline" href="../liunian.html">流年分析</a>
    <a class="btn btn-outline" href="https://line.me/R/ti/p/@187xckjb" target="_blank" rel="noopener noreferrer" data-mx-track="line_add">Line 諮詢</a>
  </div>
</div>"""

    for side in ("site", "docs"):
        path = ROOT / side / "knowledge" / "index.html"
        new_text = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>姓名學知識｜新生兒命名・五行八字・改名・流年｜名序</title>
  <meta name="description" content="名序姓名學知識庫：年度專題、六大分類與命名知識文章，並保留原 guides 延伸閱讀。" />
  <meta name="keywords" content="姓名學知識,年度專題,新生兒命名知識,五行八字,成人改名,流年命理,文字音韻,名序" />
  <meta name="author" content="名序" />
  <meta name="robots" content="index,follow,max-image-preview:large" />
  <meta name="googlebot" content="index,follow" />
  <link rel="canonical" href="{BASE}/knowledge/index.html" />
  <meta name="theme-color" content="#f7f4ef" />
  <meta property="og:locale" content="zh_TW" />
  <meta property="og:type" content="website" />
  <meta property="og:site_name" content="名序" />
  <meta property="og:title" content="姓名學知識｜新生兒命名・五行八字・改名・流年｜名序" />
  <meta property="og:description" content="名序姓名學知識庫：年度專題、六大分類與命名知識文章，並保留原 guides 延伸閱讀。" />
  <meta property="og:url" content="{BASE}/knowledge/index.html" />
  <meta property="og:image" content="{BASE}/assets/logo.png" />
  <meta name="twitter:card" content="summary" />
  <meta name="twitter:title" content="姓名學知識｜新生兒命名・五行八字・改名・流年｜名序" />
  <meta name="twitter:description" content="名序姓名學知識庫：年度專題與常青知識文章。" />
  <meta name="twitter:image" content="{BASE}/assets/logo.png" />
  <link rel="icon" href="../assets/logo.png" type="image/png" />
  <link rel="stylesheet" href="../css/site.css?v={CSS_VER}" />
  <script src="../js/tracking-config.js?v={CSS_VER}"></script>
  <script src="../js/tracking.js?v={CSS_VER}"></script>
  <script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "CollectionPage",
  "name": "姓名學知識",
  "url": "{BASE}/knowledge/index.html",
  "description": "名序姓名學知識庫：年度專題與常青知識文章。",
  "isPartOf": {{"@type": "WebSite", "name": "名序", "url": "{BASE}/"}},
  "inLanguage": "zh-Hant"
}}
  </script>
  <script type="application/ld+json">
{{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    {{"@type": "ListItem", "position": 1, "name": "名序", "item": "{BASE}/"}},
    {{"@type": "ListItem", "position": 2, "name": "姓名學知識", "item": "{BASE}/knowledge/index.html"}}
  ]
}}
  </script>
</head>
<body data-page="knowledge" data-asset-base="../">
  <a class="skip-link" href="#main">跳至主要內容</a>
  <header id="site-header"></header>
  <main id="main">
    <section class="page-hero"><div class="container">
{body_main}
    </div></section>
  </main>
  <footer id="site-footer"></footer>
  <script src="../js/layout.js?v={CSS_VER}"></script>
  <script src="../js/site.js?v={CSS_VER}"></script>
</body>
</html>
"""
        path.write_text(new_text, encoding="utf-8", newline="\n")
        print(f"updated {path.relative_to(ROOT)}")


REVIEW_STATUS = {
    "2026-year-end-guide": "Round2 審查修正（官方連結）",
    "2027-dingwei-year-guide": "Round2 審查修正（官方連結）",
    "newborn-bazi-naming": "Round2 審查修正",
    "what-is-bazi": "Round2 審查修正",
    "five-elements-basics": "Round2 審查修正",
    "name-stroke-count": "Round2 審查修正",
    "name-auspicious-analysis": "Round2 審查修正",
    "what-is-liunian": "Round2 審查修正",
    "bazi-liunian": "Round2 審查修正",
}


def write_article_index_md(evergreen: list[dict], annual: list[dict]) -> None:
    lines = [
        "# Phase 2A 文章索引",
        "",
        "- 產生日期：2026-12-07",
        f"- 常青文章：{len(evergreen)} 篇",
        f"- 年度專題：{len(annual)} 篇",
        f"- 正式 BASE：`{BASE}`",
        "- 狀態：**Phase 2A 正式結案**（詳見 `PHASE2A_CONTENT_ENHANCEMENT_REPORT.md`、`WEBSITE_CHANGELOG.md`）",
        "- 字數：以 `python scripts/phase2a/count_chars.py` 為準",
        "- 部署：已推送 GitHub `main` → Cloudflare Workers（`https://mingxu.mingxu.workers.dev/`）",
        "",
        "## 年度專題（時效內容，與常青文分開）",
        "",
        "| 編號 | 類型 | 標題 | URL | 主要關鍵字 | 狀態 |",
        "|------|------|------|-----|------------|------|",
    ]
    for a in annual:
        url = f"/knowledge/{a['slug']}.html"
        kw = a["keywords"].split(",")[0]
        status = REVIEW_STATUS.get(a["slug"], "Round2 完成")
        lines.append(
            f"| {a['id']} | 年度專題 | {a['h1']} | `{url}` | {kw} | {status} |"
        )
    lines.extend(
        [
            "",
            "### 年度內容維護原則",
            "",
            "- 每年新增當年度歲末文章、下一年度干支／生肖指南。",
            "- **保留**舊年度文章作為歷史知識，不以新文覆蓋舊 URL。",
            "- 重要日期、節氣、假期每年依台北市政府曆象表、中央氣象署節氣資料、人事行政總處辦公日曆重新核對。",
            "- Sitemap 只納入正式發布且允許索引的文章。",
            "- 立春（八字年柱常見交界）與農曆正月初一（民俗生肖年）不得混淆；國曆 1/1 不代表進入該農曆干支年。",
            "",
            "## 常青文章（01–20）",
            "",
            "| 編號 | 分類 | 標題 | URL | 主要關鍵字 | 狀態 |",
            "|------|------|------|-----|------------|------|",
        ]
    )
    for a in evergreen:
        url = f"/knowledge/{a['slug']}.html"
        kw = a["keywords"].split(",")[0]
        status = REVIEW_STATUS.get(a["slug"], "Round2 完成")
        lines.append(
            f"| {a['id']} | {a['category']} | {a['h1']} | `{url}` | {kw} | {status} |"
        )
    lines.append("")
    out = ROOT / "docs" / "PHASE2A_ARTICLE_INDEX.md"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print(f"wrote {out.relative_to(ROOT)}")


def patch_sitemap_xml(all_articles: list[dict]) -> None:
    sys.path.insert(0, str(ROOT / "scripts"))
    import apply_seo  # noqa: E402

    for folder_name in ("site", "docs"):
        apply_seo.write_sitemap(ROOT / folder_name)
        print(f"sitemap refreshed {folder_name}")


def update_html_sitemap(all_articles: list[dict]) -> None:
    evergreen = [a for a in all_articles if a.get("kind") != "annual"]
    annual = [a for a in all_articles if a.get("kind") == "annual"]
    for side in ("site", "docs"):
        path = ROOT / side / "sitemap.html"
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8")
        annual_items = "\n".join(
            f'      <li><a href="knowledge/{a["slug"]}.html">{a["h1"]}</a></li>'
            for a in annual
        )
        ever_items = "\n".join(
            f'      <li><a href="knowledge/{a["slug"]}.html">{a["h1"]}</a></li>'
            for a in evergreen
        )
        section = (
            '<h2>年度專題</h2>\n    <ul class="related-list">\n'
            + annual_items
            + "\n    </ul>\n"
            + '<h2>姓名學知識文章</h2>\n    <ul class="related-list">\n'
            + ever_items
            + "\n    </ul>\n"
        )
        if "姓名學知識文章" in text:
            text = re.sub(
                r"(?:<h2>年度專題</h2>\s*<ul class=\"related-list\">.*?</ul>\s*)?<h2>姓名學知識文章</h2>\s*<ul class=\"related-list\">.*?</ul>",
                section.strip(),
                text,
                count=1,
                flags=re.S,
            )
        else:
            text = text.replace(
                "</div></section>\n  </main>",
                section + "</div></section>\n  </main>",
                1,
            )
        path.write_text(text, encoding="utf-8", newline="\n")
        print(f"updated {path.relative_to(ROOT)}")


def main() -> None:
    assert len(EVERGREEN) == 20, len(EVERGREEN)
    assert len(ANNUAL) == 2, len(ANNUAL)
    slugs = [a["slug"] for a in ALL_ARTICLES]
    assert len(slugs) == len(set(slugs)), "duplicate slugs"

    prepared_all = write_articles(ALL_ARTICLES)
    prepared_ever = [a for a in prepared_all if a.get("kind") != "annual"]
    prepared_annual = [a for a in prepared_all if a.get("kind") == "annual"]
    # kind may be lost if not in prepare - it's copied via dict(a)
    if not prepared_annual:
        prepared_annual = [prepare(a) for a in ANNUAL]
        prepared_ever = [prepare(a) for a in EVERGREEN]

    update_knowledge_index(EVERGREEN, ANNUAL)
    write_article_index_md(EVERGREEN, ANNUAL)
    update_html_sitemap(ALL_ARTICLES)
    patch_sitemap_xml(ALL_ARTICLES)
    print(
        f"OK Phase 2A generated evergreen={len(EVERGREEN)} annual={len(ANNUAL)}"
    )


if __name__ == "__main__":
    main()
