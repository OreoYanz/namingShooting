/** 名序官網 · 共用 Header / Footer（Phase 1 導覽） */
(function () {
  const BASE = (document.body && document.body.dataset.assetBase) || "";
  function u(path) {
    return BASE + path;
  }

  const page = (document.body.dataset.page || "").trim();
  const year = new Date().getFullYear();

  function isActivePage(keys) {
    const list = Array.isArray(keys) ? keys : [keys];
    return list.some(function (k) {
      return page === k;
    });
  }

  function navItem(href, label, keys) {
    const active = isActivePage(keys || href.replace(".html", "").replace(/\//g, "-"));
    return (
      '<li><a href="' +
      u(href) +
      '" class="' +
      (active ? "active" : "") +
      '">' +
      label +
      "</a></li>"
    );
  }

  const servicesOpen = isActivePage(["newborn", "rename", "liunian"]);
  const navHtml =
    navItem("index.html", "首頁", "home") +
    navItem("knowledge/index.html", "姓名學知識", ["knowledge", "guides"]) +
    navItem("names/index.html", "名字寓意", "names") +
    navItem("tools/index.html", "命名工具", "tools") +
    navItem("daily.html", "每日吉祥", ["daily", "daily-day"]) +
    navItem("works.html", "命名案例", "works") +
    navItem("about.html", "關於名序", "about") +
    navItem("contact.html", "聯絡我們", "contact") +
    '<li class="nav-item-has-sub' +
    (servicesOpen ? " is-open" : "") +
    '">' +
    '<button type="button" class="nav-sub-toggle" aria-expanded="' +
    (servicesOpen ? "true" : "false") +
    '" aria-controls="navServicesSub">服務<span class="nav-caret" aria-hidden="true"></span></button>' +
    '<ul class="nav-sub" id="navServicesSub">' +
    navItem("newborn.html", "新生兒命名", "newborn") +
    navItem("rename.html", "專業改名", "rename") +
    navItem("liunian.html", "流年分析", "liunian") +
    '<li><a href="' +
    u("index.html#services") +
    '">服務總覽與價格</a></li>' +
    "</ul></li>";

  const header = document.getElementById("site-header");
  if (header) {
    header.className = "site-header";
    header.innerHTML =
      '<div class="header-inner">' +
      '<a class="brand-link" href="' +
      u("index.html") +
      '" aria-label="名序首頁">' +
      '<img class="brand-logo" src="' +
      u("assets/logo.png") +
      '" width="40" height="40" alt="" />' +
      '<span class="brand-name">名序</span></a>' +
      '<button type="button" class="nav-toggle" id="navToggle" aria-expanded="false" aria-controls="siteNav" aria-label="開啟選單">' +
      "<span></span><span></span><span></span></button></div>" +
      '<button type="button" class="nav-backdrop" id="navBackdrop" aria-label="關閉選單" tabindex="-1"></button>' +
      '<nav class="site-nav" id="siteNav" aria-label="主要導覽">' +
      "<ul>" +
      navHtml +
      "</ul>" +
      '<div class="nav-cta">' +
      '<a class="btn btn-primary" href="https://line.me/R/ti/p/@187xckjb" target="_blank" rel="noopener noreferrer" data-mx-track="line_add">Line 諮詢</a>' +
      "</div></nav>";
    const backdrop = document.getElementById("navBackdrop");
    const nav = document.getElementById("siteNav");
    if (backdrop) document.body.appendChild(backdrop);
    if (nav) document.body.appendChild(nav);
  }

  const footer = document.getElementById("site-footer");
  if (footer) {
    footer.className = "site-footer";
    footer.innerHTML =
      '<div class="container"><div class="footer-grid">' +
      "<div><p class=\"footer-brand\">名序</p>" +
      "<p>以命為本，以字成名。<br />一名一序，一生一願。</p>" +
      '<p class="footer-legal">替每一個人生，寫下值得珍藏的第一行文字。</p></div>' +
      "<div><h4>服務</h4><ul>" +
      '<li><a href="' +
      u("newborn.html") +
      '">新生兒命名</a></li>' +
      '<li><a href="' +
      u("rename.html") +
      '">專業改名</a></li>' +
      '<li><a href="' +
      u("liunian.html") +
      '">流年分析</a></li>' +
      '<li><a href="' +
      u("contact.html") +
      '#line">Line 諮詢</a></li>' +
      '<li><a href="' +
      u("index.html") +
      '#purchase-flow">購買流程</a></li></ul></div>' +
      "<div><h4>認識名序</h4><ul>" +
      '<li><a href="' +
      u("knowledge/index.html") +
      '">姓名學知識</a></li>' +
      '<li><a href="' +
      u("names/index.html") +
      '">名字寓意</a></li>' +
      '<li><a href="' +
      u("tools/index.html") +
      '">命名工具</a></li>' +
      '<li><a href="' +
      u("daily.html") +
      '">每日吉祥</a></li>' +
      '<li><a href="' +
      u("works.html") +
      '">命名案例</a></li>' +
      '<li><a href="' +
      u("guides/index.html") +
      '">命名知識（原 guides）</a></li>' +
      '<li><a href="' +
      u("faq.html") +
      '">常見問題</a></li>' +
      '<li><a href="' +
      u("sitemap.html") +
      '">網站地圖</a></li></ul></div>' +
      "<div><h4>聯絡</h4><ul>" +
      '<li><a href="' +
      u("contact.html") +
      '">聯絡方式</a></li>' +
      '<li><a href="' +
      u("contact.html") +
      '#line">Line 官方帳號</a></li>' +
      '<li><a href="mailto:nameshootingmingxu@gmail.com">電子信箱</a></li>' +
      '<li><a href="https://tw.shp.ee/WSCcyTJW" target="_blank" rel="noopener noreferrer">蝦皮賣場</a></li>' +
      '<li><a href="' +
      u("about.html") +
      '">關於名序</a></li></ul></div></div>' +
      '<div class="footer-bottom">' +
      "<p>名序 · 版權所有 © " +
      year +
      "</p>" +
      '<p class="footer-visits">網站瀏覽：<span id="siteVisitCount">—</span> 人次</p>' +
      '<p class="footer-legal">本網站內容僅供文化參考，命理分析不構成人生保證。用字與改名請向戶政事務所確認。</p>' +
      "</div></div>";
  }

  (function mountVisitCounter() {
    const el = document.getElementById("siteVisitCount");
    if (!el) return;
    const host = (location && location.hostname) || "";
    if (!host || host === "localhost" || host === "127.0.0.1") {
      el.textContent = "—";
      return;
    }
    const storageKey = "mx_visit_counted_v1";
    const cacheKey = "mx_visit_count_v1";
    const apiBase = "https://abacus.jasoncameron.dev";
    const ns = "mingxu.mingxu.workers.dev";
    const key = "mingxu";

    function paint(n) {
      const num = Number(n);
      if (!isFinite(num) || num < 0) {
        el.textContent = "—";
        return;
      }
      el.textContent = Math.floor(num).toLocaleString("zh-TW");
    }

    const cached = sessionStorage.getItem(cacheKey);
    if (cached) paint(cached);

    const already = sessionStorage.getItem(storageKey) === "1";
    const endpoint = already
      ? apiBase + "/get/" + encodeURIComponent(ns) + "/" + encodeURIComponent(key)
      : apiBase + "/hit/" + encodeURIComponent(ns) + "/" + encodeURIComponent(key);

    fetch(endpoint, { method: "GET", mode: "cors", credentials: "omit" })
      .then(function (res) {
        if (!res.ok) throw new Error("counter failed");
        return res.json();
      })
      .then(function (data) {
        const value = data && (data.value != null ? data.value : data.count);
        if (value == null) throw new Error("no value");
        sessionStorage.setItem(cacheKey, String(value));
        if (!already) sessionStorage.setItem(storageKey, "1");
        paint(value);
      })
      .catch(function () {
        if (!cached) el.textContent = "—";
      });
  })();
})();
