# 名序官網盤點報告（Mingxu 2.0 前置）

- 盤點日期：2026-12-07
- 範圍：`site/` 來源、`docs/` 發布根、DailyPaperCut 每日發布、WinForms 案例發布、部署與 SEO
- 狀態：**僅盤點與規劃，尚未進入 Phase 1 大規模改站**

---

## 1. 正式網域與部署方式（已確認）

| 項目 | 現況 |
|------|------|
| **正式對外網域** | `https://mingxu.mingxu.workers.dev` |
| Canonical／OG／Sitemap／Daily SEO | 皆使用上述網域（`scripts/apply_seo.py`、`daily_seo.py`） |
| 發布目錄 | `docs/`（Cloudflare Worker `wrangler.toml` → `[assets] directory = "./docs"`） |
| 編輯來源 | `site/`（文案／結構優先改這裡，再同步至 `docs/`） |
| 自動部署 | GitHub Actions `Deploy Cloudflare`：`push` 到 `main` 且變更 `docs/**` 時 `wrangler deploy` |
| 歷史殘留 | 註解與 commit 訊息仍常寫「GitHub Pages」；另可見 `pages-build-deployment` workflow。**對外 canonical 已是 Workers，不可擅自改正式網域。** |
| `site` ↔ `docs` | DailyPaperCut／WinForms 發布通常兩邊同寫；手動改站需避免只改一邊 |

**結論：** 正式網域維持 `mingxu.mingxu.workers.dev`。擴充時所有新頁 canonical／sitemap 沿用此 BASE。若 GitHub Pages 仍指向同 repo `docs/`，可視為冗餘鏡像，Phase 1 不主動關閉，但文件與 SEO 以 Workers 為準。

---

## 2. 現有功能總覽

### 2.1 服務與品牌頁（須保留）

| 路徑 | 功能 |
|------|------|
| `/` `index.html` | 品牌首頁：服務、成果展示、每日入口、購買流程、Line |
| `/about.html` | 品牌故事／理念 |
| `/newborn.html` | 新生兒命名服務 |
| `/rename.html` | 專業改名服務 |
| `/liunian.html` | 流年分析服務 |
| `/works.html` | 真實案例（讀 `data/cases.json`） |
| `/faq.html` | 常見問題 |
| `/contact.html` | 聯絡／Line／Email／蝦皮 |
| `/privacy.html` | 隱私權政策 |

### 2.2 知識內容（既有，須保留網址）

| 路徑 | 說明 |
|------|------|
| `/guides/index.html` | 命名知識總覽 |
| `/guides/naming-methods.html` | 命名方法 |
| `/guides/how-to-choose.html` | 如何選名 |
| `/guides/phonology.html` | 音韻 |
| `/guides/preferred-chars.html` | 用字偏好 |
| `/guides/auspicious-days.html` | 今日宜忌與吉祥日 |
| `/guides/rename-timing.html` | 改名時機 |
| `/guides/rename-reason.html` | 改名原因 |
| `/guides/zibei.html` | 字輩 |

> Phase 2「姓名學知識庫」若遷到 `/knowledge/`，**不可刪除** `/guides/*`；需保留頁面或 301／同等轉址。

### 2.3 每日吉祥（須完整保留流程與歷史）

| 項目 | 現況 |
|------|------|
| Hub | `/daily.html` |
| 逐日頁 | `/daily/YYYYMMDD.html`（約 **74** 篇 HTML） |
| JSON | `/data/daily/*.json`（約 **74**）、`daily_latest.json`、`daily_archive.json` |
| 前端 | `js/daily.js`（首頁日曆／展示） |
| 宜忌詞彙 | `data/yi_ji_glossary.json` + DailyPaperCut `config/yi_ji_glossary.json` |
| 產生 | DailyPaperCut `generate_daily` → GIF／MP4／文案 |
| 上官網 | `engine/publishers/site.py` → 同步 media + JSON + HTML |
| SEO 渲染 | `engine/publishers/daily_seo.py`（含未來日 `noindex,follow`） |
| Sitemap | 每日發布會更新；`apply_seo.py` 的 sitemap **未列全部 daily**，以 daily 流程寫入為主 |
| 排程 | `run_daily_auto.py` 預產 N 天；官網支援排程日顯示 |

### 2.4 互動／展示（輕量）

| 項目 | 現況 |
|------|------|
| 成果展示 | `js/showcase.js`、首頁 `#showcase` |
| 案例卡 | `js/cases.js` + `data/cases.json`（約 **24** 筆，WinForms 匯出合併） |
| 字雲／字樣 | `js/wordcloud.js` + `data/wordcloud.json`（約 **23** 項，**非完整字典**） |
| 瀏覽人次 | `layout.js` 全站計數（非 localhost） |
| 追蹤 | `tracking-config.js` + `tracking.js`（Meta Pixel／Google Ads／**GA4 目前為空字串未啟用**） |

### 2.5 未公開入口

| 路徑 | 說明 |
|------|------|
| `/xmas-okinawa-gift.html` | 無導覽、`noindex`、robots Disallow；僅知情連結可開 |

### 2.6 共用元件現況

- Header／Footer：`js/layout.js` 動態注入（導覽含服務頁直連）
- 樣式：`css/site.css`
- **尚無**：獨立 Breadcrumb 元件、文章卡片元件庫、HTML Sitemap、`404.html`

---

## 3. 資料來源對照

| 資料 | 來源 | 消費者可見？ | 風險／備註 |
|------|------|--------------|------------|
| 每日吉祥媒體／文案 | DailyPaperCut 產製 → `site`+`docs` | 是 | 不可另建第二套 daily 來源 |
| 案例字卡 | WinForms `CaseSitePublisher` → `cases.json` | 是（應已匿名化） | 擴充時勿寫入可識別個資／內部引擎細節 |
| wordcloud | 站內靜態 JSON | 是 | **不可**當 Phase 3 完整字義庫 |
| 字庫／五格／引擎 | WinForms／內部 Naming Engine | **否** | 官網工具須本機規則＋可追溯公開來源，不可接引擎 |
| OAuth／API Token | `.env`、App.config | **否** | 絕不進 `site/`／`docs/` |

---

## 4. SEO／技術現況與缺口

**已有**

- 多數主頁 Title／Description／Canonical／OG
- 部分 JSON-LD（Organization／ProfessionalService／CollectionPage 等）
- `sitemap.xml`、`robots.txt`
- Daily 獨立 HTML + 未來日 noindex 策略

**缺口（相對 2.0 規格）**

- 無 `404.html`
- 無 HTML Sitemap
- GA4 Measurement ID 未填；事件模型未達規格（article_view／tool_use 等）
- 導覽未對齊新規（知識／字庫／工具缺席；服務頁擠在主 nav）
- `/guides/` 深度有限（9 頁），未達知識庫 20 篇規模
- 無 `/knowledge/`、`/names/`、`/tools/`
- Sitemap 產生器分裂：`apply_seo.py` vs `daily_seo.write_sitemap`，需統一策略
- `site`／`docs` 雙份維護易漂移
- 註解仍寫 GitHub Pages，易誤導維運

---

## 5. 潛在風險

1. **改導覽／首頁區塊** → 可能影響既有內部連結與 CTA 轉換。
2. **搬移 guides** → SEO 掉收錄；必須保留舊 URL 或正確轉址。
3. **只改 `site/` 未同步 `docs/`** → 線上仍舊版。
4. **重寫 daily 路徑或 JSON schema** → 破壞歷史 74 篇與自動發布。
5. **工具頁誤連內部引擎／上傳個資** → 違反規格與隱私。
6. **字義資料杜撰或混流** → 專業信任與法規／品牌風險。
7. **canonical 改網域** → 明確禁止；維持 Workers 網域。

---

## 6. 必須保留的既有功能（清單）

1. 三大服務頁：newborn／rename／liunian  
2. about／faq／contact／works／privacy  
3. 完整 daily hub + `daily/YYYYMMDD.html` 歷史與媒體  
4. DailyPaperCut → site/docs → git push → Cloudflare 流程  
5. WinForms → cases.json 發布流程（公開授權／匿名化前提下）  
6. `/guides/*` 既有 URL  
7. Line／蝦皮等既有 CTA  
8. 品牌視覺（Logo、色系、東方溫暖風格）  
9. 正式網域與 canonical 規則  

---

## 7. 可能造成 SEO 影響的修改（需審慎）

| 修改 | 影響 | 建議 |
|------|------|------|
| 主 nav 標籤／結構 | 內鏈權重重分配 | 漸進；保留服務頁可達 |
| 首頁區塊重排 | 關鍵字與 CTA 曝光 | 維持品牌＋服務轉換，非文章牆 |
| guides → knowledge | 舊 URL 失效 | 保留 guides 或 301 |
| sitemap 重產邏輯 | 漏列／重複 | 合併產生器並回歸測試 |
| 大量新 URL（字頁／文章） | 爬取預算 | 分批上架、品質優先 |
| robots／noindex 誤設 | 整站或工具頁被擋 | 變更需 checklist |

---

## 8. Phase 1 修改計畫（待確認後才實作）

**目標：** 架構與共用元件，不大改內容深度。

### 8.1 建議實作範圍

1. 新增目錄骨架（空或佔位 hub 頁即可先上線）：  
   - `/knowledge/`（或 `knowledge/index.html`）  
   - `/names/`  
   - `/tools/`  
2. 更新 `layout.js` 導覽為新規八項＋保留服務入口（服務可放次選單／footer／首頁區塊，避免主 nav 過擠）。  
3. 首頁增補入口卡：知識／字庫／工具／每日／案例／FAQ／LINE；**不**做成大量文章列表。  
4. 抽出／補強共用樣式元件：麵包屑、文章卡、分類卡、相關閱讀、CTA 服務塊、行動版選單（在既有 CSS 上擴充）。  
5. 補 `404.html`、評估 HTML Sitemap 初版。  
6. Sitemap／robots：納入新 hub；**不**刪 daily／guides。  
7. 雙向同步：`site/` 與 `docs/` 同批提交。  
8. 產出／更新：`WEBSITE_ARCHITECTURE.md`、`WEBSITE_CHANGELOG.md` 初稿。

### 8.2 Phase 1 明確不做

- 不寫 20 篇知識長文（Phase 2）  
- 不建 200 字字典（Phase 3）  
- 不做五格／音韻計算工具本體（Phase 4）  
- 不重做 DailyPaperCut 資料管線（Phase 5 再加月曆等）  
- 不改正式網域、不接 Naming Engine  

### 8.3 Phase 1 建議測試

- 桌面／手機導覽與 CTA  
- 既有服務頁、daily 今日／歷史、guides、works、contact 可開  
- 新 hub 200、canonical 正確  
- Console 無錯誤；無水平溢出  
- sitemap 含新路徑且仍含關鍵舊路徑  

### 8.4 待你確認的決策點

1. 主 nav 是否採「八項主結構 + 服務收進『服務』下拉／首頁區塊」？（建議是）  
2. `/knowledge/` 上線初期：僅分類佔位，或同步把現有 guides 以「相關閱讀」鏈過去？  
3. GitHub Pages 鏡像：維持現狀／僅文件標註以 Workers 為準？（建議後者，不關部署）  

---

## 9. 後續文件（本階段僅建立本檔）

依規格後續還需：

- `docs/WEBSITE_ARCHITECTURE.md`  
- `docs/SEO_KEYWORD_MAP.md`  
- `docs/WEBSITE_CHANGELOG.md`  
- `docs/WEBSITE_TEST_REPORT.md`  

**現況：** 先交付本 `WEBSITE_AUDIT.md`，**等待確認後再開始 Phase 1**。

---

## 10. 摘要結論

官網已是可運作的品牌＋服務＋每日吉祥＋淺層指南站；正式網域與 Cloudflare `docs/` 部署已對齊。2.0 應在**不破壞 URL／daily／服務頁**前提下，以共用架構與新 hub（knowledge／names／tools）做穩定擴充。字義庫與工具需另建可追溯資料與瀏覽器端規則，**不可**把 `wordcloud.json` 或內部引擎當來源。
