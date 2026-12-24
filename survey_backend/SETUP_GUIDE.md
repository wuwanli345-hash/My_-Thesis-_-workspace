# 餐廳滿意度調查 — 線上問卷部署與資料分析手冊（SETUP_GUIDE.md）

本手冊說明如何將本問卷網頁部署到 **GitHub Pages**，並透過 **Google Apps Script** 將受試者作答結果免費、即時寫入你自己的 **Google 試算表**。

## 產出檔案一覽

| 檔案 / 目錄 | 說明 |
| :--- | :--- |
| `docs/index.html` | 響應式單檔線上問卷網頁（含知情同意分流、即時進度條、草稿自動暫存與本機預覽模式） |
| `survey_backend/Code.gs` | Google Apps Script 後端接收器（貼入 Google 試算表使用，共 `14` 欄，含併發鎖與公式注入防護） |
| `survey_backend/SETUP_GUIDE.md` | 本部署指南、欄位對照表與 Python 資料分析起始腳本 |

> **本機預覽提示：** 直接雙擊 `docs/index.html` 以瀏覽器開啟，即可在「預覽測試模式」下體驗知情同意分流、五點量表互動、開放題填答與 JSON／Markdown 備份下載。

---

## 步驟一：建立 Google 試算表並部署 Apps Script（約 3 分鐘）

1. 前往 [Google 試算表](https://sheets.google.com/) 建立一份新試算表（例如命名為 `RESTAURANT_SAT_V1_原始資料`）。
2. 點選上方選單：**擴充功能 → Apps Script**。
3. 刪除編輯器預設程式碼，將 `survey_backend/Code.gs` **完整複製貼上**，按 `Ctrl + S` 儲存。
4. **建立表頭與欄位對照表：**
   - 上方函式選單選擇 **`setupSheets`**，點選 **執行**。
   - 首次執行會出現 Google 權限確認：點選 **審查權限 → 選擇你的帳號 → 左下角「進階」→「前往……（不安全）」→「允許」**（因屬個人自建腳本未上架商店，此為正常提示）。
   - 回到 Google 試算表即可看到自動建立好的 **`問卷原始資料`** 與 **`欄位對照表`** 兩個分頁。
5. **部署為網頁應用程式（Web App）：**
   - 點選右上角 **部署 → 新增部署作業** → 類型選 **網頁應用程式**。
   - **執行身分**：`我`（你的 Google 帳號）
   - **誰可以存取**：`所有人`（讓受試者無需登入 Google 即可送出問卷）
   - 點選 **部署**，複製產生的 **網頁應用程式網址**（結尾為 `/exec`）。
6. **健康檢查：** 直接用瀏覽器打開剛複製的 `/exec` 網址，看到 `{"status":"ok", "service":"餐廳滿意度調查", "column_count":14, ...}` 即代表後端就緒！

> **日後修改 `Code.gs` 注意事項：** 修改程式碼後，請到「部署 → 管理部署作業 → 編輯（鉛筆圖示）→ 版本選『**建立新版本**』→ 部署」才會生效；若曾更動欄位數量，請先清空空白或測試中的 `問卷原始資料` 分頁再重新執行一次 `setupSheets`。

---

## 步驟二：將 Apps Script 網址填入 `docs/index.html`

1. 開啟 `docs/index.html`，搜尋 `GAS_WEB_APP_URL`。
2. 將佔位字串替換為步驟一複製的 `/exec` 網址（替換後頂部的黃色預覽模式提示條會自動消失）：
   ```javascript
   const CONFIG = {
     GAS_WEB_APP_URL: "https://script.google.com/macros/s/你的部署ID/exec",
     SURVEY_CODE: "RESTAURANT_SAT_V1",
     REQUIRE_PASSCODE: false,
     STORAGE_KEY: "restaurant_sat_v1_draft"
   };
   ```
3. （選配）若需防外部人員誤填，可在 `survey_backend/Code.gs` 設定 `EXPECTED_PASSCODE`（重發新版本），並將 `docs/index.html` 的 `REQUIRE_PASSCODE` 設為 `true`。

---

## 步驟三：Push 上 GitHub 並開啟 GitHub Pages

1. **推送至 GitHub：**
   ```bash
   git add docs/index.html survey_backend/Code.gs survey_backend/SETUP_GUIDE.md
   git commit -m "Add restaurant satisfaction interactive web survey"
   git push origin main
   ```
2. **開啟 GitHub Pages：**
   - 進入你的 GitHub 儲存庫網頁 → **Settings → Pages**。
   - **Source** 選擇 **Deploy from a branch** → Branch 選 `main`，資料夾選 **`/docs`** → 點擊 **Save**。
   - 等待約 1–2 分鐘，頁面會顯示正式問卷網址（`https://<你的帳號>.github.io/<儲存庫名稱>/`）。

---

## 步驟四：正式收件前試填與資料分析範本

1. **雙裝置試填測試：** 正式發放前，請務必用**電腦與手機**各開啟網址測試「不同意分流」、「漏填必填提示」與「正常送出」，確認 Google 試算表有收到測試列後，再將測試列刪除。
2. **Python (`pandas`) 匯入與資料分析起始範例：**
   - 從 Google 試算表選擇「檔案 → 下載 → 逗號分隔值 (.csv)」，存為 `survey_raw.csv`：

```python
import pandas as pd

# 讀取原始資料
df = pd.read_csv("survey_raw.csv")

# 1. 篩選同意參與問卷者，並檢視填答耗時分布（可視需要剔除極速亂填，如 < 10 秒）
valid_df = df[df["research_consent"] == "agree"].copy()
if "duration_seconds" in valid_df.columns:
    print("填答耗時分布（秒）：\n", valid_df["duration_seconds"].describe())

# 2. 五題李克特滿意度量表（本問卷皆為正向題，1=最低 ~ 5=最高）
likert_cols = ["sat_food", "sat_service", "sat_environment", "sat_price", "sat_overall"]
for col in likert_cols:
    valid_df[col] = pd.to_numeric(valid_df[col], errors="coerce")

# 計算前四面向平均分與五題整體滿意度平均分
valid_df["sat_facets_mean"] = valid_df[["sat_food", "sat_service", "sat_environment", "sat_price"]].mean(axis=1)
valid_df["sat_total_mean"] = valid_df[likert_cols].mean(axis=1)

print("\n各題描述性統計：")
print(valid_df[likert_cols + ["sat_facets_mean", "sat_total_mean"]].describe().round(2))

# 3. 各構面與整體滿意度（sat_overall）之 Pearson 相關係數
print("\n各面向與整體滿意度相關：")
print(valid_df[likert_cols].corr()["sat_overall"].round(3))

# 4. 彙整開放式質性回饋（過濾空白）
open_cols = ["open_highlight", "open_improvement", "open_revisit_factors"]
for col in open_cols:
    responses = valid_df[col].dropna().astype(str).str.strip()
    responses = responses[responses != ""]
    print(f"\n[{col}] 有效文字回饋數：{len(responses)}")

print("\n有效樣本數：", len(valid_df))
```

---

## 附錄：問卷構面與欄位摘要（共 14 欄）

| 順序 | 欄位代碼 (`Column Key`) | 題目與選項說明 | 所屬構面 / 類別 | 資料型別 | 必填 / 反向 |
| :---: | :--- | :--- | :--- | :--- | :--- |
| 1 | `server_received_at` | 伺服器收件時間 (Asia/Taipei) | Meta | Text | 系統自動產生 |
| 2 | `submission_id` | 收執編號（如 `RS-20261224-...`） | Meta | Text | 前端自動產生 |
| 3 | `survey_code` | 問卷代碼 (`RESTAURANT_SAT_V1`) | Meta | Text | 前端自動產生 |
| 4 | `client_submitted_at` | 前端送出時間 (ISO 8601) | Meta | Text | 前端自動產生 |
| 5 | `duration_seconds` | 填答耗時（秒） | Meta | Number | 前端自動計算 |
| 6 | `research_consent` | 研究參與知情同意 (`agree` / `decline`) | Ethics | Text | 必填 |
| 7 | `sat_food` | Q1. 我對餐廳的餐點的菜色與口味感到滿意（1–5） | Likert_Satisfaction | Number | 必填（正向） |
| 8 | `sat_service` | Q2. 我對餐廳服務人員的服務態度感到滿意（1–5） | Likert_Satisfaction | Number | 必填（正向） |
| 9 | `sat_environment` | Q3. 我對餐廳的用餐環境感到滿意（1–5） | Likert_Satisfaction | Number | 必填（正向） |
| 10 | `sat_price` | Q4. 我對餐廳的餐點價格感到滿意（1–5） | Likert_Satisfaction | Number | 必填（正向） |
| 11 | `sat_overall` | Q5. 整體而言，我對此次用餐體驗感到滿意（1–5） | Likert_Satisfaction | Number | 必填（正向） |
| 12 | `open_highlight` | 開放題 1. 你覺得這家餐廳有什麼令人印象深刻的特色？ | Open_Ended | Text | 選填 |
| 13 | `open_improvement` | 開放題 2. 您認為餐廳有哪些值得改善的地方？ | Open_Ended | Text | 選填 |
| 14 | `open_revisit_factors` | 開放題 3. 哪些因素會影響您再次光顧這間餐廳的意願？ | Open_Ended | Text | 選填 |
