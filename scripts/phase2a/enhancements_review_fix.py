# -*- coding: utf-8 -*-
"""Round-2 review fixes: official links + weak-article supplements. Applied after round2."""
from __future__ import annotations

TAIPEI_CAL = (
    "https://www-ws.gov.taipei/001/Upload/439/relfile/21703/3425086/"
    "62fa408e-4732-455e-ae09-f6cfc66f7377.pdf"
)
DGPA_ANNOUNCE = "https://www.dgpa.gov.tw/information?pid=12983&uid=82"
DGPA_HOLIDAY_PDF = (
    "https://www.dgpa.gov.tw/FileConversion?filename=dgpa%2Ffiles%2F202605%2F"
    "b3f2c62b-8de9-4e29-b8ea-64069be0cc2b.pdf&name=%E9%99%84%E8%A1%A81.pdf&nofilter="
)
# Stable uploads mirror of calendar tables (also states private sector follows Labor Act)
DGPA_CAL_NOTE = "https://www.dgpa.gov.tw/uploads/dgpa/files/202609/116%E5%B9%B4%E8%BE%A6%E5%85%AC%E6%97%A5%E6%9B%86%E8%A1%A8-5.pdf"

# Kangxi stroke citation pages (public Kangxi transcriptions)
KANGXI_LIN = "https://www.hanyuzidian.net/kangxi/26519.html"  # 林 8
KANGXI_WANG = "https://www.hanyuzidian.net/kangxi/29579.html"  # 王：康熙字頭常標 5
KANGXI_ZI = "https://www.hanyuzidian.net/kangxi/23376.html"  # 子 3
KANGXI_AN = "https://www.hanyuzidian.net/kangxi/23433.html"  # 安 6
KANGXI_MING = "https://www.hanyuzidian.net/kangxi/26126.html"  # 明 8
KANGXI_YU = "https://zdic.net/hans/%E5%AE%87"  # 宇 6
ZDIC_WANG = "https://zdic.net/hans/%E7%8E%8B"  # 漢典亦標康熙 5

REVIEW: dict[str, str] = {}


def _a(slug: str, html: str) -> None:
    REVIEW[slug] = html


_a(
    "2026-year-end-guide",
    f"""
      <h2 id="official-sources-2026">官方資料來源（可點擊）</h2>
      <ul class="related-list">
        <li><a href="{TAIPEI_CAL}" target="_blank" rel="noopener noreferrer">台北市政府《2027 曆象表》PDF</a>（立春時刻等節氣資料）</li>
        <li><a href="{DGPA_ANNOUNCE}" target="_blank" rel="noopener noreferrer">行政院人事行政總處：2027 年辦公日曆相關公告</a></li>
        <li><a href="{DGPA_HOLIDAY_PDF}" target="_blank" rel="noopener noreferrer">116 年（2027）政府行政機關紀念日及節日連續假期一覽表（附表 PDF）</a></li>
        <li><a href="{DGPA_CAL_NOTE}" target="_blank" rel="noopener noreferrer">116 年政府行政機關辦公日曆表（PDF，文內註明民間企業依勞基法）</a></li>
      </ul>
      <p class="hub-note">上述連續假期僅適用<strong>政府行政機關</strong>辦公日曆；民間企業是否比照，依勞動法令與各雇主規定，<strong>不是</strong>全台統一休假義務。</p>
""",
)

_a(
    "2027-dingwei-year-guide",
    f"""
      <h2 id="official-sources-2027">官方資料來源（可點擊）</h2>
      <ul class="related-list">
        <li><a href="{TAIPEI_CAL}" target="_blank" rel="noopener noreferrer">台北市政府《2027 曆象表》PDF</a>（立春 2 月 4 日 09:46 等）</li>
        <li><a href="{DGPA_ANNOUNCE}" target="_blank" rel="noopener noreferrer">行政院人事行政總處：2027 年辦公日曆相關公告</a></li>
        <li><a href="{DGPA_HOLIDAY_PDF}" target="_blank" rel="noopener noreferrer">116 年（2027）政府行政機關連續假期一覽表（附表 PDF）</a>：春節相關為 2 月 4 日至 2 月 10 日</li>
        <li><a href="{DGPA_CAL_NOTE}" target="_blank" rel="noopener noreferrer">116 年政府行政機關辦公日曆表 PDF</a>（文內說明民間企業放假依勞動部／勞基法規範）</li>
      </ul>
      <p>日期再確認（台灣時間）：立春 <strong>2027/2/4 09:46</strong>；農曆正月初一 <strong>2027/2/6</strong>；政府行政機關春節連假 <strong>2027/2/4～2/10</strong>。請以最新官方公告為準。</p>
      <h2 id="case-2027-prep">迎接丁未年：可執行準備清單（非吉凶預言）</h2>
      <ol>
        <li>把立春、正月初一、機關連假三個日期分開記在行事曆，避免把「換年」搞混。</li>
        <li>若你任職民間企業，連假請對照公司公告／勞基法，勿直接套用機關附表。</li>
        <li>年度目標只選 1～3 項，並寫下第一季可檢查的具體步驟。</li>
      </ol>
""",
)

_a(
    "newborn-bazi-naming",
    """
      <h2 id="case-teaching-bazi-naming">教學假設：如何閱讀「已排好的」四柱再談用字</h2>
      <p><strong>重要：</strong>下列干支為<strong>教學假設命盤</strong>，不是依真實出生日時由本站排盤得出，也不是真實客戶資料。若要對真實日期排盤，須使用標明曆法規則的工具或命理師，並接受軟體／流派差異。</p>
      <p>出生資料進入四柱的概念流程：國曆日時（必要時加出生地規則）→ 依曆法換算年／月／日／時干支 → 得到四柱。月柱常與<strong>節氣</strong>相關；民俗生肖年則常看正月初一——兩者不要混。</p>
      <table class="content-table">
        <thead><tr><th>柱</th><th>假設干支（教學）</th><th>閱讀時問什麼</th></tr></thead>
        <tbody>
          <tr><td>年柱</td><td>甲辰</td><td>年干支在該派裡如何參與旺衰／格局？</td></tr>
          <tr><td>月柱</td><td>丙寅</td><td>月令是否被當作論勢關鍵？</td></tr>
          <tr><td>日柱</td><td>戊午（假設日主戊）</td><td>日干是誰？喜用大致往哪裡談？</td></tr>
          <tr><td>時柱</td><td>癸亥</td><td>時辰若前後一小時，時柱是否可能改變？</td></tr>
        </tbody>
      </table>

      <h3>判讀過程示範（教學步驟，非真實結論）</h3>
      <ol>
        <li><strong>固定日主：</strong>先認日干「戊」——後續喜忌都以「對日主有利／不利」來談，而不是只看生肖龍。</li>
        <li><strong>看月令氣氛：</strong>月支「寅」在許多子平說法裡偏木氣／生長象；會問：這是否讓土日主偏弱或仍有根氣？答案依流派而異，重點是分析者有沒有說清楚假設。</li>
        <li><strong>掃一眼生剋線索：</strong>年干甲（木）→ 可能生／洩／剋的路徑要對日主戊說明；時干癸（水）對土的關係也要納入，而不是只挑一個「好看」的字。</li>
        <li><strong>標出不確定：</strong>時柱若出生時間在交界，亥／子可能互換——命名結論應標「時辰不確定時，用字方向權重下降」。</li>
        <li><strong>收斂成用字方向：</strong>假設某派整理後說「喜木、忌再加重燥火」——這只是篩字權重，不是保證。</li>
      </ol>
      <p><strong>命名示範讀法（非保證）：</strong>字池可先收字義／該派歸木的候選，但仍必須通過姓氏連讀與字輩。若木旁字全部難念，應降低命理權重，而不是硬湊。</p>
      <p>年、月、日、時四柱是<strong>同一命盤的四層時間符號</strong>；命名參考的是「整盤談話後的用字方向」，不是只看年柱生肖。</p>
""",
)

_a(
    "what-is-bazi",
    """
      <h2 id="case-bazi-structure">四柱結構表（天干＋地支）</h2>
      <p>每一柱 = 1 個天干 + 1 個地支。四柱共八個字，故稱八字。</p>
      <table class="content-table">
        <thead><tr><th></th><th>年柱</th><th>月柱</th><th>日柱</th><th>時柱</th></tr></thead>
        <tbody>
          <tr><td>天干</td><td>□</td><td>□</td><td>□（日主）</td><td>□</td></tr>
          <tr><td>地支</td><td>□</td><td>□</td><td>□</td><td>□</td></tr>
        </tbody>
      </table>

      <h2 id="case-teaching-bazi-plate">教學示例：假設四柱（非真實日期排盤）</h2>
      <p>下列為<strong>假設</strong>八字，僅供認識結構。本站<strong>未</strong>宣稱它對應某個真實出生日時。</p>
      <table class="content-table">
        <thead><tr><th></th><th>年</th><th>月</th><th>日</th><th>時</th></tr></thead>
        <tbody>
          <tr><td>天干</td><td>甲</td><td>丙</td><td>戊</td><td>癸</td></tr>
          <tr><td>地支</td><td>辰</td><td>寅</td><td>午</td><td>亥</td></tr>
        </tbody>
      </table>
      <p>閱讀順序示範：先認日干（戊）→ 看月支（寅）在該派如何論勢 → 再看其餘干支如何生剋日主。細節依流派而異。</p>

      <h2>節氣換月、年界與時間不確定</h2>
      <ul>
        <li><strong>換月</strong>：月柱常依節氣（月建），不是農曆初一自動換月。</li>
        <li><strong>換年</strong>：八字流年常見立春界；民俗生肖常見正月初一界；國曆 1/1 又是另一套。</li>
        <li><strong>時辰不確定</strong>：時柱可能落在兩個時辰之間，結論應保留彈性。</li>
      </ul>
""",
)

_a(
    "name-auspicious-analysis",
    """
      <h2 id="case-wuge-compare">完整五格比較：林子安 vs 林明宇（同一公式、示範筆畫）</h2>
      <p>公式同五格文「單姓雙名」：天=姓+1；人=姓+名1；地=名1+名2；外=名2+1；總=三字和。筆畫採本站示範用姓名學常見計法：林 8、子 3、安 6、明 8、宇 6（可追溯連結見筆畫文；<strong>非</strong>宣稱已對全部字完成無爭議交叉核對）。</p>
      <table class="content-table">
        <thead><tr><th>格</th><th>林子安（8+3+6）</th><th>林明宇（8+8+6）</th></tr></thead>
        <tbody>
          <tr><td>天格</td><td>8+1=<strong>9</strong></td><td>8+1=<strong>9</strong></td></tr>
          <tr><td>人格</td><td>8+3=<strong>11</strong></td><td>8+8=<strong>16</strong></td></tr>
          <tr><td>地格</td><td>3+6=<strong>9</strong></td><td>8+6=<strong>14</strong></td></tr>
          <tr><td>外格</td><td>6+1=<strong>7</strong></td><td>6+1=<strong>7</strong></td></tr>
          <tr><td>總格</td><td><strong>17</strong></td><td><strong>22</strong></td></tr>
        </tbody>
      </table>
      <table class="content-table">
        <thead><tr><th>使用面向</th><th>林子安</th><th>林明宇</th></tr></thead>
        <tbody>
          <tr><td>字義</td><td>子＋安，安定意象清楚</td><td>明＋宇，明朗／空間意象</td></tr>
          <tr><td>音韻</td><td>聲調有起伏，宜試喊</td><td>「明明／明宇」聽感不同，宜聽寫</td></tr>
          <tr><td>實際使用</td><td>書寫負擔中等</td><td>「明」易寫；整體仍需家人接受度</td></tr>
        </tbody>
      </table>
      <p>結論示範：五格數字不同，不自動等於「哪個保證比較好」。應在同一規則下比較結構差異，再把音義與家庭條件放進決策；不要只看單一網站吉凶章。</p>
""",
)

_a(
    "what-is-liunian",
    """
      <h2 id="case-liunian-dayun">流年與大運：關係示範（教學）</h2>
      <p><strong>比喻：</strong>大運像好幾年的「季節背景」，流年像「這一年的天氣」。兩者都是命理符號語言，不能直接等同，也不能取代現實條件。</p>
      <table class="content-table">
        <thead><tr><th>層次</th><th>時間尺度</th><th>在談什麼</th><th>常見誤解</th></tr></thead>
        <tbody>
          <tr><td>大運</td><td>多年一段</td><td>較長背景氣象</td><td>以為大運＝每年細節</td></tr>
          <tr><td>流年</td><td>一年干支</td><td>當年與命盤／大運互動</td><td>以為流年＝必然事件預告</td></tr>
          <tr><td>生肖運勢</td><td>年支通俗文</td><td>十二類粗分</td><td>以為等於個人流年細盤</td></tr>
        </tbody>
      </table>
      <p><strong>假設示範：</strong>某人正走「偏穩定」的大運背景，某流年被描述為「變動較多」。可執行翻譯是「今年少同時開三條新線」，而不是「一定破財／離婚」。生肖專欄若沒有月日時，更不能替代個人流年。</p>
""",
)

_a(
    "bazi-liunian",
    """
      <h2 id="case-liunian-reading">假設教學案例：讀一年流年（非預言）</h2>
      <p><strong>假設條件：</strong>日主為甲木（教學假設）；原局地支假設含<strong>午、丑</strong>（僅教學用，非真實排盤）；當前大運地支假設為<strong>辰</strong>（土氣較顯）；流年為<strong>丁未</strong>。此例<strong>不是</strong>真實客戶，也<strong>不</strong>保證任何人的丁未年結果。</p>
      <ol>
        <li><strong>流年干支進入分析：</strong>把「丁」「未」放進與日主、大運、原局地支的關係裡看，而不是只看生肖羊。</li>
        <li><strong>天干生剋（概念）：</strong>丁火對甲木，在五行口訣上有「木生火」的洩身象意——是否為喜為忌，仍看整盤與流派，不能單憑口訣定生死。</li>
        <li><strong>地支互動（具體到本假設）：</strong>
          <ul>
            <li><strong>丑未沖：</strong>流年未對原局丑，傳統上常描述「土氣被沖動」。教學上只表示「變動張力上升」，不是自動等於破財或健康凶事。</li>
            <li><strong>午未合（或緊鄰互動）：</strong>流年未與原局午接近／相合時，有人談「火土黏合、節奏變慢或人情糾結」——仍要問該派把這讀成壓力還是助力。</li>
            <li><strong>辰未關係：</strong>大運辰與流年未同屬土類，可能被讀成「土氣疊加」；疊加是過旺還是有用，取決於日主喜忌，不能見土就吉或就凶。</li>
          </ul>
        </li>
        <li><strong>為何不能見沖就判凶：</strong>同一「丑未沖」，喜忌、通關、大運背景與現實行程都會改變解讀；恐嚇式一句話通常省略了這些條件。</li>
        <li><strong>轉成生活提醒：</strong>若主題是「土氣動、不宜同時鋪太廣」，可執行版是：Q1 只保留兩個關鍵專案、重大合約多一次法務檢查——以行動管理風險，而不是等待命運判決。</li>
      </ol>
""",
)

_a(
    "five-elements-basics",
    """
      <h2 id="case-wuxing-reading">教學假設：同一「水剋火」在兩種盤勢的讀法</h2>
      <p>下列為<strong>教學假設</strong>，不是真實命盤排盤結果。</p>
      <table class="content-table">
        <thead><tr><th>假設情境</th><th>口訣表象</th><th>較穩妥的讀法</th></tr></thead>
        <tbody>
          <tr><td>火為喜用且偏弱</td><td>水剋火</td><td>可能被讀成「喜用受剋」，優先問生活上是否壓力過大，而非直接判凶</td></tr>
          <tr><td>火偏旺、水為調候</td><td>水剋火</td><td>可能被讀成「調候／洩秀」，重點在節奏與休息，而非恐嚇式預言</td></tr>
        </tbody>
      </table>
      <p>結論：五行生剋是關係語言；離開全盤喜忌談單句口訣，容易誤導。</p>
""",
)

_a(
    "name-stroke-count",
    f"""
      <h2 id="kangxi-sources">康熙筆畫查證來源（五字逐一可點擊）</h2>
      <p>下列連結指向公開《康熙字典》字頭／漢典康熙欄，供逐字核對。<strong>不要</strong>只用教育部現代國語辭典筆畫當作康熙輸入。本站示範採康熙字頭常見計法：林 8、王 <strong>5</strong>、子 3、安 6、明 8（與公開康熙字頭一致）。</p>
      <ul class="related-list">
        <li>林（8）：<a href="{KANGXI_LIN}" target="_blank" rel="noopener noreferrer">漢語字典網康熙「林」</a></li>
        <li>王（5）：<a href="{KANGXI_WANG}" target="_blank" rel="noopener noreferrer">漢語字典網康熙「王」</a>；另見<a href="{ZDIC_WANG}" target="_blank" rel="noopener noreferrer">漢典「王」康熙欄</a></li>
        <li>子（3）：<a href="{KANGXI_ZI}" target="_blank" rel="noopener noreferrer">漢語字典網康熙「子」</a></li>
        <li>安（6）：<a href="{KANGXI_AN}" target="_blank" rel="noopener noreferrer">漢語字典網康熙「安」</a></li>
        <li>明（8）：<a href="{KANGXI_MING}" target="_blank" rel="noopener noreferrer">漢語字典網康熙「明」</a></li>
        <li>宇（6，五格比較用）：<a href="{KANGXI_YU}" target="_blank" rel="noopener noreferrer">漢典「宇」</a>（標示康熙筆畫 6）</li>
      </ul>
      <p>教育部辭典適合查<strong>現代字義與現行字形</strong>；五格若依康熙字表，必須固定同一輸入標準。若某字無法在可靠來源確認，應標示「待查」或改用不爭議用字。</p>
""",
)


def apply_review(slug: str, body: str) -> str:
    extra = REVIEW.get(slug)
    if not extra:
        return body
    return body.rstrip() + "\n" + extra
