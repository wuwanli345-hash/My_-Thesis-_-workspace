# CLAUDE.md — 《刷到的中國》碩士論文多代理協作全域規範（12/16–12/17 最新同步版）

本檔案位於你的預設論文工作資料夾 `C:\Users\USER\我在碩班的日子\碩論寶寶孵成中\2027碩論`，與課程工作區 `C:\Users\USER\Documents\GitHub\My_-Thesis-_-workspace` 雙邊同步，並直接掛載本機 24 篇原典向量檢索庫（1,955 個切塊）與三個隔離子代理。

---

## 1. 核心檔案定位與單一事實來源（Mandatory Grounding）
每次進行章節改寫、文獻檢索、問卷核對或審查前，必先確認以下檔案：
- **最新論文全文現行稿：** `①論文撰寫作業區✨\小紅書接觸程度、對中國好感與威脅感知之關係_論文全文_第一至三章_現行版.docx`
- **最新修訂紀錄與決議：** `②第一階段口試集中區🎯\③第一階段口試修正\`（特別是 `5MEETING指導會議紀錄_1210.docx`、`第三章分析方法_PROCESS改寫說明_1210.docx`、`第一至三章_好感九題改寫說明_1216.docx`）
- **結構化研究規格書：** `C:\Users\USER\Documents\GitHub\My_-Thesis-_-workspace\PROJECT.md`（v1.1，已同步至 12/16 最新架構）
- **24 篇原典全文 Markdown（嚴格唯讀）：** `C:\Users\USER\Documents\GitHub\My_-Thesis-_-workspace\01_PAPERS\extracted_text\`
- **多代理交接草稿區：** `C:\Users\USER\Documents\GitHub\My_-Thesis-_-workspace\03_drafts\`（`_outline_plan.md`、`_evidence_list.md`、`_audit_report.md`）

## 2. 12/16 最新研究架構定錨（嚴禁退回舊版 SEM 或整體好感 3 題）
- **題目：** 刷到的中國：小紅書接觸程度、對中國好感與威脅感知之關係（研究生：吳宛秝／指導教授：周書羽 助理教授）
- **理論主幹：** 以**涵化理論（Cultivation Theory）**為上位框架，保留**重複曝光（Mere Exposure）**、**媒介化跨群體接觸（Mediated Intergroup Contact）**與**情感捷思（Affect Heuristic）**為解釋機制；以**群際威脅理論（Stephan et al., 2009）**界定現實性威脅（第二章保留象徵性威脅定義，說明本研究聚焦現實性威脅；使用與滿足不列為主軸）。
- **主要自變項（X）：** **限制前半年觀看頻率（U1，約 2025/6–11）**；另設限制前使用年資（U2）與近三個月觀看頻率（X1）為補充指標；X4（中國生活娛樂）／X5（中國時事政治軍事）為探索性分析；使用經驗依 U1×X1 分四組（不稱自然實驗）。維持篩選題 A2（現居臺灣 18–29 歲青年，不納入國外留學生）。
- **中介變項（M — 12/16 改為三類九題平行中介）：** 刪除原整體好感 3 題，改採 Crites et al. (1994) 三組六點語意差異詞（負面—正面、不喜歡—喜歡、不好—好）分別測量三個對象，共 9 題：
  - **對中國人民的好感（M1–M3）**
  - **對中國文化與生活的好感（M4–M6）**
  - **對中國政府的好感（M7–M9）**
  - *預先處理規則*：若 EFA 顯示「中國人民」與「中國文化與生活」無法區分，則合併為「對中國社會的好感」，改採兩平行中介（社會、政府）。
- **依變項（Y）：** 聚焦兩類現實性群體威脅（六點同意尺度），**已刪除象徵性威脅（Yc1–Yc3）與延伸假設 H2c、H3c**：
  - **軍事威脅感知（Ya1–Ya3，其中 Ya3 為生命與財產安全）**
  - **經濟威脅感知（Yb1–Yb3）**
- **假設與研究問題：** H1（U1 → 三類好感，a 路徑）、H2a/H2b（三類好感 → 軍事／經濟威脅，b 路徑）、H3a/H3b（U1 經三類好感對軍事／經濟威脅之特定間接效果，a×b）、RQ1（總效果 c 與直接效果 c′）。
- **資料分析（12/10 決議改回 SPSS＋PROCESS Model 4，不用 SEM）：** 先以 **EFA（5 個題組共 15 題：M1–M9、Ya1–Ya3、Yb1–Yb3）＋ Cronbach's α** 檢驗測量品質，通過後取平均分數；再以 **SPSS＋PROCESS Model 4（平行中介，Hayes, 2022）** 針對軍事威脅與經濟威脅各估計一次（納入年齡、性別、教育程度、政黨傾向 C4、政治興趣 C5、國族認同 C12、國防與兩岸新聞 C6、赴中國經驗 C7–C8 為控制變項；5,000 次百分位拔靴法，不以總效果顯著為前提，Hayes, 2009）。

## 3. 本機向量檢索與嚴格事實錨定紀律
- **中轉英雙語檢索：** 全程以嚴謹學術繁體中文互動；呼叫 MCP `literature-workflow` 的 `search_paper_chunks`（或備援指令 `& "C:\Users\USER\.venvs\thesis_env\python.exe" "C:\Users\USER\Documents\GitHub\My_-Thesis-_-workspace\SCRIPTS\paper_retriever_mcp.py" search "<English query>"`）時，**一律傳入精確英文學術關鍵詞**。
- **強制直查原文：** 任何引文、卷期頁碼（例如 Park, 2012 本機原文僅載 `15:136–159` 與 DOI `10.1080/15205436.2011.558804`，**期號需查證**，須以 PDF 或期刊官網核對後方可填入）、DOI、樣本數與統計檢定值，**必須直接核對 `extracted_text/*.md` 或原始 PDF**；若本機原文未涵蓋，必須明確標註「需查證」，嚴禁憑印象猜測卷期或捏造統計值。
- **嚴守橫斷與測量限制：** 依 Maxwell & Cole (2007)，所有估計值嚴格限定為「橫斷樣本中的統計關聯與統計間接效果」，絕不做因果宣稱；並如實揭露平均分數迴歸未處理測量誤差。

## 4. 隔離多代理協作與 HITL 暫停點
- 本專案已於 `.claude/agents/` 配置三個隔離上下文子代理，**嚴禁單視窗自寫自審**：
  1. `evidence-retriever`：中轉英檢索＋直查原文，寫入 `C:\Users\USER\Documents\GitHub\My_-Thesis-_-workspace\03_drafts\_evidence_list.md`（完成後強制停於 **HITL Gate 1** 等候 PI 確認）。
  2. `academic-drafter`：僅依據核可大綱與 `_evidence_list.md` 起草概念中心段落，保留 APA 7 與 `[EV-XX]` 編號。
  3. `fact-auditor`：於完全隔離視窗逐字逐數反查草稿與原文，輸出四態判定（`[通過]`/`[證據不足]`/`[疑似錯引]`/`[推論過度]`）至 `C:\Users\USER\Documents\GitHub\My_-Thesis-_-workspace\03_drafts\_audit_report.md`（嚴禁直接改寫草稿正文；完成後停於 **HITL Gate 2** 由 PI 裁決，上限 2–3 輪）。

## 5. 日常改稿工作節奏（12/17 訂）
- **小單元三段接力：** 每次只鎖定 1 個小節或 1–2 個黃色 `【待補】`，嚴禁一次重寫整章。
  1. **查證據：** 派 `evidence-retriever` 從 `①論文撰寫作業區✨\使用文獻\` 與本機 24 篇向量庫抓帶頁碼原文 → 停於 **HITL 1** 等 PI 確認，不直接寫正文。
  2. **照原文風補寫：** 先讀現行版 Word 鄰近段落掌握 PI 語氣，再由 `academic-drafter`（或主視窗）**只用剛核可的證據**寫銜接段落。
  3. **換分身挑毛病：** 派隔離 `fact-auditor` 抓卷期 DOI 錯植、數據誤譯、橫斷寫成因果、殘留舊版 SEM／Yc／整體好感 3 題用語 → 停於 **HITL 2**，由 PI 確認後自行貼回 Word 開追蹤修訂。
- **寫入交接檔前先備份：** 覆寫 `_evidence_list.md`、`_audit_report.md` 前先檢視既有內容，必要時以日期另存備份（例：`_audit_report_1210_pilot.md`）。
- **依階段派工：**

  | 階段 | 派給代理 | PI 握住 |
  | --- | --- | --- |
  | 12/17–12/24（12/23 指導會議＋問卷定稿） | `fact-auditor` 全本一致性掃描（現行版 Word vs 12/16 九題版問卷之變項代號、假設、分析方法，抓殘留 SEM／整體 3 題／Yc，只列清單不改原檔）；`evidence-retriever` 逐一清 `【需查證】` | 與周老師確認九題計分與問卷定稿 |
  | 12/28–1/5（認知試填 5–8 人） | 將口頭回饋筆記歸納為「受訪者誤解清單」與修訂對照表 | 親自試填訪談與判斷題目微調 |
  | 2–3 月（約 400 份 → SPSS／PROCESS Model 4） | 把 EFA、α、PROCESS 報表整理成 APA 7 表格與結果段初稿，再派 `fact-auditor` 逐一核對 b、p、95% CI 與報表一致、無因果字眼 | 施測、資料清理、三條路徑的理論解讀 |
- **會議後記憶同步：** 新會議紀錄放進 `2027碩論\②第一階段口試集中區🎯\③第一階段口試修正\` 後，PI 說「同步更新 CLAUDE.md」→ 讀該檔，**同步更新 `2027碩論` 與 `My_-Thesis-_-workspace` 兩邊 CLAUDE.md**，並列出變更請 PI 確認。
- **新論文入庫：** 新 PDF 另複製一份至 `C:\Users\USER\Documents\GitHub\My_-Thesis-_-workspace\01_PAPERS\inbox\`，告知後以 `literature-workflow` 轉成 `extracted_text\*.md` 並重建向量庫（留意過濾只含頁首頁尾的無效切塊）。
