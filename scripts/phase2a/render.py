#!/usr/bin/env python3
"""Shared HTML renderer for Phase 2A knowledge articles."""
from __future__ import annotations

import json
from typing import Any

BASE = "https://mingxu.mingxu.workers.dev"
OG_IMAGE = f"{BASE}/assets/logo.png"
CSS_VER = "1.0.80"


def dumps_ld(obj: Any) -> str:
    return json.dumps(obj, ensure_ascii=False, indent=2)


def render_article(a: dict) -> str:
    slug = a["slug"]
    url = f"{BASE}/knowledge/{slug}.html"
    title = a["title"]
    page_title = a.get("page_title") or f"{title}｜名序"
    desc = a["description"]
    keywords = a["keywords"]
    category = a["category"]
    category_id = a["category_id"]
    h1 = a["h1"]
    lead = a["lead"]
    body = a["body"]
    faqs = a.get("faqs") or []
    takeaways = a.get("takeaways") or []
    related = a.get("related") or []
    guides = a.get("guides") or []
    cta = a["cta"]  # dict: heading, text, primary_href, primary_label, optional secondary

    faq_html = ""
    if faqs:
        parts = ['<h2>常見問題</h2>']
        for q, ans in faqs:
            parts.append(
                f'<details class="faq-item"><summary>{q}</summary>\n'
                f"        <p>{ans}</p></details>"
            )
        faq_html = "\n".join(parts)

    take_html = ""
    if takeaways:
        items = "".join(f"<li>{t}</li>" for t in takeaways)
        take_html = f"<h2>重點整理</h2>\n      <ul>{items}</ul>"

    related_items = []
    for href, label in related:
        related_items.append(f'<li><a href="{href}">{label}</a></li>')
    for href, label in guides:
        related_items.append(f'<li><a href="{href}">{label}</a></li>')
    related_html = (
        '<h2>相關閱讀</h2>\n      <ul class="related-list">'
        + "".join(related_items)
        + "</ul>"
        if related_items
        else ""
    )

    sec_btn = ""
    if cta.get("secondary_href"):
        sec_btn = (
            f' <a class="btn btn-outline" href="{cta["secondary_href"]}"'
            f'{cta.get("secondary_attrs", "")}>{cta["secondary_label"]}</a>'
        )
    line_btn = (
        ' <a class="btn btn-outline" href="https://line.me/R/ti/p/@187xckjb" '
        'target="_blank" rel="noopener noreferrer" data-mx-track="line_add">Line 諮詢</a>'
    )

    article_ld = {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": h1,
        "description": desc,
        "inLanguage": "zh-Hant",
        "author": {"@type": "Organization", "name": "名序"},
        "publisher": {
            "@type": "Organization",
            "name": "名序",
            "logo": {"@type": "ImageObject", "url": OG_IMAGE},
        },
        "mainEntityOfPage": {"@type": "WebPage", "@id": url},
        "image": [OG_IMAGE],
        "url": url,
        "isPartOf": {
            "@type": "WebSite",
            "name": "名序",
            "url": f"{BASE}/",
        },
        "articleSection": category,
    }
    crumb_ld = {
        "@context": "https://schema.org",
        "@type": "BreadcrumbList",
        "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "名序", "item": f"{BASE}/"},
            {
                "@type": "ListItem",
                "position": 2,
                "name": "姓名學知識",
                "item": f"{BASE}/knowledge/index.html",
            },
            {
                "@type": "ListItem",
                "position": 3,
                "name": category,
                "item": f"{BASE}/knowledge/index.html#{category_id}",
            },
            {"@type": "ListItem", "position": 4, "name": h1, "item": url},
        ],
    }

    return f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>{page_title}</title>
  <meta name="description" content="{desc}" />
  <meta name="keywords" content="{keywords}" />
  <meta name="author" content="名序" />
  <meta name="robots" content="index,follow,max-image-preview:large" />
  <meta name="googlebot" content="index,follow" />
  <link rel="canonical" href="{url}" />
  <meta name="theme-color" content="#f7f4ef" />
  <meta property="og:locale" content="zh_TW" />
  <meta property="og:type" content="article" />
  <meta property="og:site_name" content="名序" />
  <meta property="og:title" content="{page_title}" />
  <meta property="og:description" content="{desc}" />
  <meta property="og:url" content="{url}" />
  <meta property="og:image" content="{OG_IMAGE}" />
  <meta property="og:image:alt" content="名序 Logo" />
  <meta name="twitter:card" content="summary" />
  <meta name="twitter:title" content="{page_title}" />
  <meta name="twitter:description" content="{desc}" />
  <meta name="twitter:image" content="{OG_IMAGE}" />
  <link rel="icon" href="../assets/logo.png" type="image/png" />
  <link rel="apple-touch-icon" href="../assets/logo.png" />
  <link rel="stylesheet" href="../css/site.css?v={CSS_VER}" />
  <script src="../js/tracking-config.js?v={CSS_VER}"></script>
  <script src="../js/tracking.js?v={CSS_VER}"></script>
  <script type="application/ld+json">
{dumps_ld(article_ld)}
  </script>
  <script type="application/ld+json">
{dumps_ld(crumb_ld)}
  </script>
</head>
<body data-page="knowledge" data-asset-base="../">
  <a class="skip-link" href="#main">跳至主要內容</a>
  <header id="site-header"></header>
  <main id="main">
    <section class="page-hero"><div class="container">
      <nav class="breadcrumb" aria-label="麵包屑">
        <a href="../index.html">首頁</a> <span class="sep">/</span>
        <a href="index.html">姓名學知識</a> <span class="sep">/</span>
        <a href="index.html#{category_id}">{category}</a> <span class="sep">/</span>
        <span aria-current="page">{h1}</span>
      </nav>
      <h1>{h1}</h1>
      <p class="lead">{lead}</p>
    </div></section>
    <section class="section"><div class="container content-block reveal">
{body}

      {faq_html}

      {take_html}

      {related_html}

      <p class="hub-note">本文為文化與方法說明，供理解與討論參考；不同姓名學／命理流派規則可能不同，亦不構成人生保證或法律／戶政程序建議。用字與改名請向戶政事務所確認。</p>
    </div></section>

    <section class="section"><div class="container reveal"><div class="cta-band">
      <h2>{cta['heading']}</h2>
      <p>{cta['text']}</p>
      <a class="btn btn-gold" href="{cta['primary_href']}">{cta['primary_label']}</a>{sec_btn}{line_btn}
      <p style="margin-top:0.85rem"><a href="index.html">返回姓名學知識</a></p>
    </div></div></section>
  </main>
  <footer id="site-footer"></footer>
  <script src="../js/layout.js?v={CSS_VER}"></script>
  <script src="../js/site.js?v={CSS_VER}"></script>
</body>
</html>
"""
