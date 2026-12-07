# 名序官網架構（Mingxu 2.0 · Phase 1 + 2A）

- 更新日期：2026-12-07
- 正式網域：`https://mingxu.mingxu.workers.dev`
- 編輯來源：`site/`
- 發布根目錄：`docs/`（Cloudflare Workers Assets）
- Checkpoint：`checkpoint/pre-phase1`

---

## 1. 目錄角色

| 路徑 | 角色 |
|------|------|
| `site/` | 主要編輯來源（文案、結構、共用 JS/CSS） |
| `docs/` | 正式發布目錄（`wrangler.toml` → `[assets] directory = "./docs"`） |
| `DailyPaperCut/` | 每日吉祥產生與發布（寫入 `site/` + `docs/`） |
| `winforms/` | 案例等桌面端匯出（可能更新兩邊） |
| `scripts/apply_seo.py` | 核心頁 SEO head／sitemap／robots（sitemap 自動發現 `knowledge/*.html` + daily） |
| `scripts/check_site_docs_sync.py` | **唯讀**同步檢查（不覆蓋檔案） |
| `scripts/phase2a/` | Phase 2A 知識文章產生器（`generate.py`） |

**原則：** 不合併 `site/` 與 `docs/`；手動改站先改 `site/`，再同步至 `docs/`；DailyPaperCut／WinForms 發布流程維持兩邊同寫。

---

## 2. 導覽（Phase 1）

主導覽八項（`site/js/layout.js`）：首頁、姓名學知識、名字寓意、命名工具、每日吉祥、命名案例、關於名序、聯絡我們。  
另：**服務**下拉（新生兒命名／專業改名／流年分析／服務總覽）。  
`data-page="knowledge"`（含 guides）會高亮「姓名學知識」。

---

## 3. 路由地圖

### 既有（不可刪除）

- 服務與品牌頁、`/daily.html`、`/daily/YYYYMMDD.html`
- `/guides/*` 全部原網址

### Phase 1 hub

- `/knowledge/index.html`、`/names/index.html`、`/tools/index.html`
- `/404.html`、`/sitemap.html`

### Phase 2A 知識文章

**常青（20）**  
路徑：`/knowledge/<slug>.html`  
分類：新生兒命名（4）、五行與八字（4）、姓名學（4）、成人改名（3）、流年命理（3）、文字音韻（2）

**年度專題（時效，分開管理）**  
- `/knowledge/2026-year-end-guide.html`  
- `/knowledge/2027-dingwei-year-guide.html`  

完整清單見 `docs/PHASE2A_ARTICLE_INDEX.md`。

文章結構：唯一 H1、Breadcrumb、H2/H3、FAQ（`<details>`）、重點整理、相關閱讀（含 guides）、服務 CTA。  
SEO：Title、Description、Canonical、OG、Article + BreadcrumbList JSON-LD。  
**不使用** FAQPage JSON-LD（避免為搜尋版面虛構適用條件）。

### 年度內容維護

- 每年新增：當年度歲末文 + 下一年度干支／生肖指南（新 slug，不覆蓋舊文）。
- 舊年度文章保留為歷史知識；Sitemap 只收正式發布且可索引頁。
- 節氣／春節／行政假日每年重核：台北市曆象表、氣象署節氣、人事行政總處辦公日曆。
- 寫作時必須區分：立春（常見八字年柱界）、正月初一（民俗生肖年）、國曆 1/1。

---

## 4. 產生與維護（Phase 2A）

```bash
python scripts/phase2a/generate.py
python scripts/phase2a/accept_test.py
python scripts/check_site_docs_sync.py --report docs/WEBSITE_SYNC_CHECK.md
```

內容來源：`articles_01_10.py`、`articles_11_20.py`、`articles_annual.py`、`expansions.py`；版型：`render.py`。

---

## 5. SEO 與追蹤

- Canonical／OG／Sitemap BASE：`https://mingxu.mingxu.workers.dev`
- `sitemap.xml` ≈ 109 URLs（核心 + 20 knowledge + hub + ~74 daily）
- GA4：`ga4MeasurementId` 空白＝停用

---

## 6. 部署

編輯 `site/` → 同步 `docs/` → push `docs/**` → Workers 部署。  
Phase 2B／2C（字義庫、互動工具）尚未開發。
