# YouTube Shorts 自動上傳設定

產生當日包完成後，可自動把 `short/daily_YYYYMMDD.mp4` 上傳成 YouTube Shorts。

## 1. Google Cloud

1. 開啟 [Google Cloud Console](https://console.cloud.google.com/)
2. 建立（或選取）專案
3. **API 和服務 → 資料庫** → 啟用 **YouTube Data API v3**
4. **API 和服務 → 憑證 → 建立憑證 → OAuth 用戶端 ID**
   - 應用程式類型選 **桌面應用程式**
5. 下載 JSON，存成：

```
DailyPaperCut/config/youtube_client_secret.json
```

6. 若第一次用 OAuth：到 **OAuth 同意畫面**（或 **Google Auth Platform → Audience**）
   - 使用者類型可選「外部」
   - 測試期間把你的 Google 帳號加進「測試使用者」
   - 範圍會在授權時要求 `youtube.upload`
   - **重要**：若狀態一直停在「測試 (Testing)」，refresh token **約 7 天就失效**（`invalid_grant`）。  
     個人／自家排程請點 **Publish app（發布應用程式）**，改成 **正式環境 (In production)**，再重新跑一次本機授權。  
     這不是「永久密碼」，而是長效 refresh token；未使用超過約 6 個月、或你撤銷授權仍會失效。  
   - 若「發布應用程式」按鈕反灰：到 **品牌** 補齊 **首頁網址**、**隱私權政策網址**（可用  
     `https://mingxu.mingxu.workers.dev/` 與 `https://mingxu.mingxu.workers.dev/privacy.html`），儲存後再回 **目標對象** 發布。

## 2. 本機授權（只需一次）

> **重要**：OAuth 用戶端類型請選 **桌面應用程式**，不要選「網頁應用程式」。  
> 若下載的 JSON 最外層是 `"web": { ...}`，就會出現 `redirect_uri_mismatch`。  
> 正確應為 `"installed": { ...}`。

```bash
cd DailyPaperCut
pip install google-api-python-client google-auth-oauthlib google-auth-httplib2
python youtube_auth.py
```

瀏覽器登入**要上傳 Shorts 的那個 YouTube 頻道帳號**，允許上傳。  
成功後會產生：

```
DailyPaperCut/config/youtube_token.json
```

（已在 `.gitignore`，勿提交 git）

### 若出現 `redirect_uri_mismatch`

代表憑證類型或重新導向 URI 不對，請擇一：

**A. 建議：改建成桌面應用程式**

1. Google Cloud → **API 和服務 → 憑證**
2. **建立憑證 → OAuth 用戶端 ID**
3. 應用程式類型選 **桌面應用程式**（不是網頁）
4. 下載 JSON，覆蓋 `config/youtube_client_secret.json`
5. 再執行 `python youtube_auth.py`

**B. 堅持用現有「網頁」憑證**

在該 OAuth 用戶端的「已授權的重新導向 URI」加入：

```
http://localhost:8765/
http://127.0.0.1:8765/
```

儲存後再執行 `python youtube_auth.py`。

## 3. `.env`（可選）

```env
# 預設 true：有 token 就自動上傳；設 false 可關閉
AUTO_PUBLISH_YOUTUBE=true

# 依「內容日」台北時間 00:00 排程公開（預設 true）
# 例：12/4 預產 12/5 Shorts → 上傳為排程，12/5 00:00 自動變公開
YOUTUBE_SCHEDULE_PUBLIC=true

# 關閉排程時才看：public / unlisted / private（預設 public）
# YOUTUBE_PRIVACY=public

# 上傳若因 invalid_grant 等憑證失效：自動跑 youtube_auth.py 再開瀏覽器重授權，成功後重試上傳一次
# 無人值守／無桌面時請設 false（否則可能等瀏覽器逾時）
# YOUTUBE_AUTO_REAUTH=false
# YOUTUBE_REAUTH_TIMEOUT_SEC=600

# YOUTUBE_CLIENT_SECRETS=config/youtube_client_secret.json
# YOUTUBE_TOKEN_FILE=config/youtube_token.json
# YOUTUBE_TAGS=名序,每日吉祥,剪紙,Shorts,運勢
```

未授權／沒 token 時會**略過**上傳，不中斷產生與官網發布。

上傳因憑證失效失敗時（預設開啟）：會自動執行 `python youtube_auth.py` → 瀏覽器登入 → 再上傳一次。  
請保持 OAuth 為 **In production**，否則仍可能約每 7 天需要重授權。

### 排程公開行為

| 情況 | 上傳設定 |
|------|----------|
| 內容日 00:00（台北）還在未來 | `private` + `publishAt`＝該日 00:00，到點自動公開 |
| 內容日 00:00 已過 | 立即 `public` |

預產未來多天時也會上傳 YouTube（不會一次全公開，靠排程到點才公開）。

## 4. 行為說明

- 影片：當日 `short/daily_*.mp4`（約 20 秒、直式 1080×1920）
- 標題：`名序｜每日吉祥 {日期}｜{主題} #Shorts`
- 說明：`social/youtube.txt` ＋ `#Shorts`
- 產生流程：產生 → 寄信 → 上官網 → **上傳 YouTube Shorts**（依內容日 00:00 台北排程公開）

## 5. 常見問題

| 狀況 | 處理 |
|------|------|
| `Access Not Configured` | Cloud 專案未啟用 YouTube Data API v3 |
| `access_denied` / 測試使用者 | OAuth 同意畫面加上你的帳號為測試者 |
| 約每 7 天 `invalid_grant` / Token expired or revoked | OAuth 仍在「測試」：到同意畫面／Audience **Publish app**，再跑 `python youtube_auth.py` |
| token 過期（偶發） | 再跑一次 `python youtube_auth.py` |
| 上傳成功但不是 Shorts 分頁 | 確認為直式、≤60 秒，標題／說明含 `#Shorts` |
| 授權時出現「未經驗證的應用程式」 | 個人用可按「進階 → 繼續」；若要給外人用才需送 Google 驗證 |
