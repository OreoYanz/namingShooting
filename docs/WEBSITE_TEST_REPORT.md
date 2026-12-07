# 名序官網測試報告 — Phase 1 + Phase 2A

- 測試日期：2026-12-07
- 環境：本機檔案系統驗收；正式 URL 需部署後再跑瀏覽器項目
- 字數來源：`python scripts/phase2a/count_chars.py`（與 `PHASE2A_CONTENT_ENHANCEMENT_REPORT.md` 一致）

---

## Phase 2A 驗收（已結案：Round 2 + 審查修正 + 終輪小修 + 最終收尾）

| 標準 | 結果 | 備註 |
|------|------|------|
| 22 篇文章存在於 site + docs | ✅ | 20 常青 + 2 年度 |
| 產生器可重跑不丟內容 | ✅ | round2 + `enhancements_review_fix.py` |
| 唯一 H1／Title／Description／Canonical | ✅ | URL 未改 |
| JSON-LD 合法且含必要欄位 | ✅ | Article（headline/url/description）+ BreadcrumbList；無 FAQPage |
| FAQ 每篇 3–6 | ✅ | accept_test |
| 結構案例區段 | ✅ | `id="case-"`／教學 h2／表格＋假設等，非單關鍵字 |
| 計算文指定示範資料 | ✅ | 五格／筆畫／吉凶分析 |
| 重要事實須為 `<a href>` | ✅ | 法規、辭典、康熙五字、年度官方 |
| 2026／2027 官方可點擊連結 | ✅ | 台北曆象 PDF、人事總處公告、假期附表；2026 無連結舊區已刪 |
| 本地連結存在 | ✅ | accept_test |
| 原 Guides URL 保留 | ✅ | |
| Sitemap | ✅ | ≈111 URLs；含 22 篇 knowledge |
| site/docs sync | ✅ | knowledge 一致；assets／PDF 打包排除不計為失敗 |
| DailyPaperCut | ✅ | 未改雙寫 |
| Console／手機表格 RWD | ⏳ | 屬正式部署後實機驗收；Phase 2A 內容已結案 |

指令：

```bash
python scripts/phase2a/generate.py
python scripts/phase2a/count_chars.py
python scripts/phase2a/accept_test.py
python scripts/check_site_docs_sync.py --report docs/WEBSITE_SYNC_CHECK.md
```

### 正文長度（去標籤，count_chars.py）

| slug | 字元 |
|------|------|
| newborn-naming-start | 2215 |
| newborn-bazi-naming | 2425 |
| baby-name-selection | 1562 |
| newborn-naming-taboos | 1481 |
| what-is-bazi | 1914 |
| five-elements-basics | 1735 |
| bazi-wuxing-buque | 1700 |
| name-wuxing | 1531 |
| what-is-naming-study | 1450 |
| wuge-calculation | 2351 |
| name-stroke-count | 2291 |
| name-auspicious-analysis | 1760 |
| adult-rename-guide | 1529 |
| rename-preparation | 1561 |
| rename-adaptation | 1428 |
| what-is-liunian | 1509 |
| bazi-liunian | 1924 |
| yearly-liunian-need | 1302 |
| name-phonology | 1514 |
| choosing-chinese-characters | 1451 |
| 2026-year-end-guide | 2623 |
| 2027-dingwei-year-guide | 3277 |

區間約 1302～3277；以 `count_chars.py` 為準。未灌水湊字。

---

## Phase 1 回歸（摘要）

| 標準 | 結果 |
|------|------|
| 首頁 explore + services | ✅ |
| 三 hub／404／導覽結構 | ✅ |
| 三大服務／daily×3／LINE | ✅ |
| Canonical BASE | ✅ `mingxu.mingxu.workers.dev` |

---

## 已知問題

1. 部署後需實機：手機版文章頁、Console、未知路徑 404。
2. 部分文章低於軟性字數門檻——若內容審核要求硬性 ≥1800，再於產生器補實質段落後重跑。
3. **Phase 2A 已正式結案**；Phase 2B／2C 尚未開始。正式站已依 push `main` 部署至 Workers。
