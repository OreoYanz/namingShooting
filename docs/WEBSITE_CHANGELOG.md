# 名序官網變更紀錄

## 2026-12-07 — 正式網站部署（Phase 1 + Phase 2A）

### 變更

- 將 `docs/`（含 knowledge 22 篇、hubs、sitemap、SEO）推送至 GitHub `main`，觸發 Cloudflare Workers 自動部署
- 正式 URL：`https://mingxu.mingxu.workers.dev/`
- 部署前本機驗收：`accept_test.py` PASS、`check_site_docs_sync.py` 通過
- 未納入本次 commit：DailyPaperCut／WinForms 等非官網變更

---

## 2026-12-07 — Phase 2A 正式結案

### 結論

- **Phase 2A 正式結案**：知識庫 20 篇常青 + 2 篇年度專題已完成內容、產生器、驗收與 site/docs 同步。
- 後續進入 Phase 2B／2C 或其他工作前，不以 Phase 2A 名義再改 22 篇文章正文。

### 結案基準

- `accept_test.py` PASS；`check_site_docs_sync.py` 通過
- Sitemap 含 22 篇 knowledge；URL／SEO／JSON-LD／guides 保留
- 報告：`PHASE2A_ARTICLE_INDEX.md`、`PHASE2A_CONTENT_ENHANCEMENT_REPORT.md`、`WEBSITE_TEST_REPORT.md`

---

## 2026-12-07 — Phase 2A Round 2 最終收尾

### 變更

- `name-auspicious-analysis`：修正「假設比較案例」中林明宇五格殘留文字，改為天9人16地14外7總22（與完整五格表一致）
- `accept_test.py`：鎖定林明宇完整五格字串
- 以 `count_chars.py` 重跑並同步 `PHASE2A_CONTENT_ENHANCEMENT_REPORT.md`、`WEBSITE_TEST_REPORT.md`
- 驗收：`generate`／`accept_test`／`check_site_docs_sync` 通過；未部署

### 未做

- 未大規模改寫 22 篇；未改公式／年度來源／SEO／URL／Sitemap 結構

---

## 2026-12-07 — 王字筆畫改為康熙 5

### 變更

- 「王」統一為康熙字頭 **5** 畫；「王明」五格重算為天6／人13／地9／外2／總13
- 筆畫文與來源說明移除 4／5 並存措辭

---

## 2026-12-07 — Phase 2A Round 2 終輪小修

### 變更

- 康熙示範五字（林王子安明）逐字可點擊來源；王採康熙 5 畫；去掉「已交叉核對」定案措辭
- `bazi-liunian`：補丑未沖、午未合、辰未等具體地支互動
- `newborn-bazi-naming`：補判讀過程五步
- `2026-year-end-guide`：刪除無連結舊資料來源區塊
- `accept_test.py`：官方來源必須為 `<a href>`；案例改結構檢查
- 報告與 `count_chars.py` 字數已重跑對齊

### 未做

- **未部署**正式網站（等待內容審核）

---

## 2026-12-07 — Phase 2A Round 2 審查修正

### 變更

- 新增 `scripts/phase2a/enhancements_review_fix.py`（接在 round2 之後套用）
- 年度文補上可點擊官方來源：台北市《2027 曆象表》PDF、人事總處公告、連續假期附表／辦公日曆 PDF；釐清機關假≠民間企業
- 補強：newborn-bazi-naming、what-is-bazi、five-elements-basics、name-auspicious-analysis、what-is-liunian、bazi-liunian、name-stroke-count（康熙可追溯連結）
- `accept_test.py` 加嚴：案例區段、計算資料、來源、JSON-LD 欄位、本地連結、年度官方 URL
- 文件：`PHASE2A_CONTENT_ENHANCEMENT_REPORT.md`、`WEBSITE_TEST_REPORT.md`、`PHASE2A_ARTICLE_INDEX.md`；字數以 `count_chars.py` 統一

### 未做

- **未部署**正式網站（等待內容審核）
- 未開發 Phase 2B／工具／字庫
- 未全量同步 assets；ZIP 若排除 assets 屬打包限制，非同步失敗

---

## 2026-12-07 — Phase 2A Round 2（22 篇內容品質補強）

### 變更

- 新增 `scripts/phase2a/enhancements_round2.py`，經 `generate.py` 套用至 22 篇
- 優先強化：五格計算、康熙筆畫、五行缺補、姓名五行、音韻
- 法規連結：姓名條例／施行細則／戶政司；辭典與異體字入口
- 可驗算示範：假設姓名「林子安」「王明」
- CSS：`.content-table`；資產版本 `1.0.80`
- 報告：`docs/PHASE2A_CONTENT_ENHANCEMENT_REPORT.md`
- 備份：`backups/phase2a-content-20261207/`

### 未做

- 未開發 Phase 2B／工具／字庫
- 未全量同步 assets；未動 site 專屬 PDF

---

## 2026-12-07 — Phase 2A 補充（年度專題 ×2）

### 新增

- `/knowledge/2026-year-end-guide.html`：2026 歲末整理與跨年提醒
- `/knowledge/2027-dingwei-year-guide.html`：2027 丁未羊年指南
- `scripts/phase2a/articles_annual.py`
- 知識 hub「年度專題」分類（與 20 篇常青文分開）
- 文章索引標註年度專題與維護原則

### 曆法依據（台灣時間，撰寫時核對）

- 立春 2027/2/4 09:46（台北市《2027 曆象表》／氣象署節氣資料）
- 農曆正月初一 2027/2/6；歲次丁未、生肖羊
- 政府機關春節假期 2027/2/4–2/10（人事行政總處；以最新公告為準）
- 明確區分：立春年柱交界 ≠ 正月初一生肖年 ≠ 國曆 1/1

### 未做

- 未擴充其他年度命理商品／服務頁
- 未覆蓋舊年度 URL（本批為首批年度專題）

---

## 2026-12-07 — Phase 2A（知識庫 20 篇文章）

### 新增

- `/knowledge/` 下 20 篇獨立知識文章（site + docs 同步）
- `docs/PHASE2A_ARTICLE_INDEX.md` 文章索引
- `scripts/phase2a/` 產生器、擴充段落、驗收腳本
- `knowledge/index.html` 六分類列出新文 + 原 guides 延伸閱讀
- HTML `sitemap.html` 增知識文章區塊
- `apply_seo.py`／`sitemap.xml` 納入 20 篇（總約 109 URLs）
- 同步檢查涵蓋 knowledge 文章雜湊一致

### 原則遵守

- 未改 `/guides/` URL、未複製 guides 正文成重複頁
- 未改正式網域／Canonical BASE
- 未改 DailyPaperCut／WinForms 發布流程
- 未開發字義資料庫或互動工具（非本階段）
- 流派差異有標示；無編造研究數據；無保證改運表述
- FAQ 僅 HTML，未加 FAQPage JSON-LD

### 未做（留給 2B／2C）

- 名字寓意 200 字資料庫
- 四個命名工具實作
- 更多新文章或 guides 遷移／301

---

## 2026-12-07 — Phase 1（架構與入口）

### 決策落地

- 八項主導覽 + 服務下拉；保留首頁三大服務 CTA 與品牌視覺。
- 新增 `/knowledge/`、`/names/`、`/tools/` hub；保留全部 `/guides/` 原網址。
- 正式網域維持 `https://mingxu.mingxu.workers.dev`；發布根維持 `docs/`。
- 新增唯讀 `scripts/check_site_docs_sync.py`（報告不覆蓋）。
- GA4 欄位就緒、ID 空白維持停用。

### Checkpoint

- Git branch：`checkpoint/pre-phase1`
