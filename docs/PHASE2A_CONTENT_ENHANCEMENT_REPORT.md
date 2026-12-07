# Phase 2A 內容品質補強報告（Round 2 + 審查修正 + 終輪小修）

- 日期：2026-12-07
- **狀態：Phase 2A 正式結案**
- 範圍：`/knowledge/` 22 篇（20 常青 + 2 年度）
- 作法：`expansions.py` → `enhancements_round2.py` → `enhancements_review_fix.py`，經 `generate.py` 重產 `site/` 與 `docs/`
- 備份：`backups/phase2a-content-20261207/`
- 部署：已於 2026-12-07 推送 `main` 部署至 `https://mingxu.mingxu.workers.dev/`

---

## 一、產生與測試

| 指令 | 結果 |
|------|------|
| `python scripts/phase2a/generate.py` | 通過（22 篇 HTML） |
| `python scripts/phase2a/count_chars.py` | 通過（見下表） |
| `python scripts/phase2a/accept_test.py` | **PASS**（結構案例、`<a href>` 官方來源、計算示範、JSON-LD、本地連結） |
| `python scripts/check_site_docs_sync.py --report docs/WEBSITE_SYNC_CHECK.md` | **通過**（knowledge 一致；ZIP／打包若排除 assets 不視為專案同步失敗） |

CSS：`.content-table`（`site/css/site.css` → `docs/css/site.css`），cache `v=1.0.80`。

---

## 二、正文中文字元數（`count_chars.py`，去標籤，main 內）

| 篇 | slug | 字元數 |
|----|------|--------|
| 01 | newborn-naming-start | 2215 |
| 02 | newborn-bazi-naming | 2425 |
| 03 | baby-name-selection | 1562 |
| 04 | newborn-naming-taboos | 1481 |
| 05 | what-is-bazi | 1914 |
| 06 | five-elements-basics | 1735 |
| 07 | bazi-wuxing-buque | 1700 |
| 08 | name-wuxing | 1531 |
| 09 | what-is-naming-study | 1450 |
| 10 | wuge-calculation | 2351 |
| 11 | name-stroke-count | 2291 |
| 12 | name-auspicious-analysis | 1760 |
| 13 | adult-rename-guide | 1529 |
| 14 | rename-preparation | 1561 |
| 15 | rename-adaptation | 1428 |
| 16 | what-is-liunian | 1509 |
| 17 | bazi-liunian | 1924 |
| 18 | yearly-liunian-need | 1302 |
| 19 | name-phonology | 1514 |
| 20 | choosing-chinese-characters | 1451 |
| A | 2026-year-end-guide | 2623 |
| B | 2027-dingwei-year-guide | 3277 |

說明：數字以 `count_chars.py`（最終收尾重跑）為準。`name-auspicious-analysis` 已對齊林明宇五格數字；未灌水湊字。

---

## 三、終輪小修摘要

| 項目 | 作法 |
|------|------|
| 康熙五字來源 | 林／王／子／安／明逐字 `<a href>`；**王採康熙 5 畫**（已與字頭對齊）；刪「已交叉核對」定案措辭 |
| 八字流年 | 補丑未沖、午未合、辰未土氣疊加等具體地支互動（教學假設） |
| 新生兒八字 | 補五步「判讀過程示範」 |
| 2026 年度文 | 刪除無連結的舊「資料來源」區塊，只留官方可點擊區＋週計畫 |
| 驗收腳本 | 官方來源必須落在 `<a href>`；案例改結構檢查（`id="case-"`／教學 h2／表格＋假設等） |

### 先前審查修正（仍有效）

年度官方 PDF／公告連結；what-is-bazi 結構表；五格林子安 vs 林明宇；大運／流年對照等。

---

## 四、計算示範與案例（可重新驗算）

- **林子安**（康熙常用：林8、子3、安6）：天9／人11／地9／外7／總17
- **林明宇**（明8、宇6）：天9／人16／地14／外7／總22
- **王明**（王5、明8）：天6／人13／地9／外2／總13
- 教學假設八字／流年案例皆標示「假設」，不得當真實日期排盤

---

## 五、官方／可追溯來源

| 主題 | 來源 |
|------|------|
| 2027 曆象 | [台北市政府《2027 曆象表》PDF](https://www-ws.gov.taipei/001/Upload/439/relfile/21703/3425086/62fa408e-4732-455e-ae09-f6cfc66f7377.pdf) |
| 2027 辦公日曆公告 | [人事行政總處公告](https://www.dgpa.gov.tw/information?pid=12983&uid=82) |
| 連續假期附表 | 人事總處 FileConversion 附表 PDF（`b3f2c62b-…`） |
| 改名法規 | [姓名條例](https://law.moj.gov.tw/LawClass/LawAll.aspx?pcode=D0030011)；[戶政司](https://www.ris.gov.tw/) |
| 字義（現代） | [國語辭典簡編本](https://dict.concised.moe.edu.tw/)、[異體字字典](https://dict.variants.moe.edu.tw/) |
| 康熙筆畫查證 | 林 [26519](https://www.hanyuzidian.net/kangxi/26519.html)；王 [29579](https://www.hanyuzidian.net/kangxi/29579.html)／[漢典](https://zdic.net/hans/%E7%8E%8B)；子 [23376](https://www.hanyuzidian.net/kangxi/23376.html)；安 [23433](https://www.hanyuzidian.net/kangxi/23433.html)；明 [26126](https://www.hanyuzidian.net/kangxi/26126.html)；宇 [漢典](https://zdic.net/hans/%E5%AE%87) |

---

## 六、仍待人工確認

1. 複姓真實筆畫示範目前仍有假設筆畫練公式段，對外可改為已核對姓氏。
2. 部分常青文若行銷要求硬性 ≥1800，需再補實質段落（非關鍵字）。
3. 姓名條例若修法，改名次數與事由須重核。
4. 正式部署後：瀏覽器實機（表格 RWD、Console）屬上線驗收，非 Phase 2A 未完成內容項。

---

## 七、原有功能影響

- URL／SEO／JSON-LD／sitemap／guides／DailyPaperCut：未破壞
- 未同步 site 專屬 PDF；未全量 assets 同步（打包限制時不得宣稱同步失敗）
- 重跑 `generate.py` 會保留 Round2 + 審查修正

---

## 八、結案聲明

Phase 2A（知識文章 22 篇＋產生／驗收管線）於 2026-12-07 **正式結案**。不以本階段名義再改文章正文；後續需求請另開 Phase／工單。
