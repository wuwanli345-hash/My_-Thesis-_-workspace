---
type: research_team_blueprint
blueprint_version: "1.1"
project_title: "刷到的中國：小紅書接觸程度、對中國好感與威脅感知之關係"
topology_pattern: "Orchestrator-Worker + Sequential Pipeline + Adversarial Audit"
agent_count: 4
hitl_gates: 2
created_date: "2026-12-10"
---

# 學術研究多代理團隊設計藍圖：刷到的中國（U1 限制前接觸、涵化與雙軌＋象徵性威脅 SEM 研究團隊）

## 1. 團隊總覽與協作拓撲選型 (Team Overview & Topology Selection)

- **設計目標與克服之單代理極限：** 本碩士論文（已同步至 2026/12/10 指導會議決議、107 頁修訂稿與 `PROJECT.md v1.0`）以**涵化理論（Gerbner & Gross, 1976）**為上位框架，並以 **Shrum 二階涵化判斷**銜接**情感捷思（Finucane et al., 2000；Slovic et al., 2004）**、以**使用與滿足**作選擇性使用背景說明，同時整合**線上判斷（Hastie & Park, 1986；Lodge et al., 1989）**、**媒介化跨群體接觸與擬社會接觸（Schiappa et al., 2005；Banas et al., 2020；Park, 2012）**及**群際威脅理論（Stephan et al., 2009；Riek et al., 2006）**，對接 **U1（限制前半年觀看頻率）→ M（對中國好感，六點語意差異）→ Ya（軍事）／Yb（經濟）／Yc（延伸：象徵性威脅）** 兩階段 SEM 架構（RQ1、H1、H2a–H2c、H3a–H3c）。若由單一對話視窗同時檢索、寫稿與自審，極易混淆「限制前 U1 vs. 近三個月 X1」、「實體接觸 vs. 小紅書接觸」、「現實性 vs. 象徵性威脅」或越界做出橫斷因果宣稱（違背 Maxwell & Cole, 2007）。本團隊透過四代理上下文隔離、直查原文紀律與結構化工件交接，直接支援 12/10 會議拍板後的第二章涵化改寫、第三章研究限制補寫與 `【需查證】` 清單查核。
- **採行協作拓撲組合：** 採「**人類總主持人（PI）主導之協調者派工（Orchestrator-Worker）為骨幹，單節寫作採順序流水線（Sequential Pipeline），事實核對與方法審稿採隔離對抗審查（Adversarial Audit）**」之混合拓撲；針對跨構面文獻檢索與 `【需查證】` 清單查核時，可由協調總監平行派工檢索子代理分別查核。
- **前置依據檔案：**
  - 研究規格書：`PROJECT.md`（v1.0，舊版歸檔於 `05_project_history/PROJECT_v0.1.md`）
  - 文獻比較矩陣：`02_notes/literature_matrix.md`
  - 學術空白報告：`02_notes/research_gap_statement.md`
  - 本機向量索引：`01_papers/vector_index.json`（現有 24 篇原典、1,955 個切塊；缺漏新文獻追蹤於 `01_papers/missing_papers_checklist.md`）

---

## 2. 角色名冊與最小權限邊界表 (Role Roster & Least-Privilege Boundaries)

> 注意：Human Principal Investigator（人類研究者 / PI，吳宛秝）為研究團隊最高決策者，不計入 AI 代理數量，負責問卷認知試填與正式施測、真實數據兩階段 SEM/CFA 分析以及所有階段之最終裁決權。

| 角色名稱 | 核心職責與任務邊界 | 授權工具與可讀目錄 | 允許寫入路徑 | 明確禁止事項（防越權紅線） |
| :--- | :--- | :--- | :--- | :--- |
| **協調與大綱總監**<br>(Orchestrator / Planner) | 解析 `PROJECT.md (v1.0)`、文獻矩陣、空白報告與論文 `【待補】／【需查證】` 清單，拆解任務並控管 HITL 暫停點 | 唯讀 `PROJECT.md`、`02_notes/`、`01_papers/missing_papers_checklist.md` | `03_drafts/_outline_plan.md` | 禁止自行撰寫正式章節正文；禁止跳過 HITL 閘門自動進入下一階段或未經檢索編造引文 |
| **實證檢索員**<br>(Evidence Retriever) | 執行中轉英學術查詢，**強制直查 `01_papers/extracted_text/` 原文**與 `search_paper_chunks` 提取帶頁碼與 Chunk ID 錨點之證據清單 | `search_paper_chunks`、唯讀 `01_papers/extracted_text/` 與 `02_notes/cards/` | `03_drafts/_evidence_list.md` | 禁止更動 `01_papers/` 原件與索引；禁止盲信未核對之二手卡片；禁止改寫正式草稿 |
| **學術撰稿員**<br>(Academic Drafter) | 嚴格依據大綱與已核可證據清單起草「概念中心」段落，對齊 U1／M／Ya／Yb／Yc 用語並保留 APA 7 引註與 `[EV-XX]` 編號 | 唯讀 `_outline_plan.md`、`_evidence_list.md` 與 `PROJECT.md` | `03_drafts/02_literature_review_draft.md` | 禁止憑預訓練記憶補寫清單外統計數據或書目；禁止將橫斷 SEM 關聯寫成因果推論 |
| **事實稽核與方法審稿人**<br>(Fact Auditor & Critic) | 於完全隔離的新對話脈絡中逐句反查草稿與原文，並核對跨章節題號（U1/U2/X4/X5/C12）與假設文字一致性 | `search_paper_chunks`、唯讀 `03_drafts/`、`02_notes/` 與 `01_papers/` | `03_drafts/_audit_report.md` | 禁止直接覆寫撰稿員草稿正文；禁止沿用檢索或撰稿對話脈絡自寫自審 |

---

## 3. 結構化交接契約與人類審查閘門 (Handoff Artifacts & HITL Gates)

### 3.1 交接工件規範（Shared Workspace Artifacts）
1. **大綱計畫書（`03_drafts/_outline_plan.md`）：** 針對每個小節明列「概念主題句」、「對應 RQ／假設（RQ1、H1、H2a–H2c、H3a–H3c）」、「涵化／接觸／情感捷思／威脅對接軸線」與「中轉英檢索關鍵詞清單」。
2. **實證證據清單（`03_drafts/_evidence_list.md`，Evidence List）：** 採編號條目 `[EV-01]`、`[EV-02]` 紀錄，每筆必須包含 `作者 (年份) 與核對後 DOI`、`對應原始檔案名稱`、`章節／頁碼／Chunk ID 錨點`、`逐字原文關鍵句` 及 `繁體中文精準事實摘要與測量邊界`。
3. **章節草稿（`03_drafts/02_literature_review_draft.md`）：** 採概念中心架構撰寫，所有實證主張、樣本數與統計數據皆須保留 APA 第七版文內引註與 `[EV-XX]` 編號，且與論文表 3-1 之 U1 版本完全一致。
4. **事實稽核報告（`03_drafts/_audit_report.md`）：** 逐條輸出四態判定結果——`[通過]`、`[證據不足]`、`[疑似錯引]`、`[推論過度]`，並附細微翻譯／統計精準度修正建議與 HITL Gate 2 呈報事項。

### 3.2 強制人類暫停點（Human-in-the-Loop Gates）
- **HITL Gate 1（大綱與實證證據清單核定閘門）：** 完成 `03_drafts/_outline_plan.md` 與 `03_drafts/_evidence_list.md` 後必須強制暫停，由人類 PI 核可論證主軸與文獻覆蓋度，始得進入稽核或撰稿。
- **HITL Gate 2（稽核報告衝突裁決閘門）：** 隔離稽核員完成 `03_drafts/_audit_report.md` 後必須強制暫停，呈報所有查核標籤與撰稿精準度建議；審查修訂迴圈上限為 2 至 3 輪，須由人類 PI 終局裁決。

---

## 4. Antigravity 2.0 派工與隔離驗證試跑計畫 (Orchestration & Pilot Protocol)

- **派工模式設定：** 採用 Antigravity 2.0 主對話視窗擔任「協調與大綱總監（Coordinator）」，透過 `define_subagent` / `invoke_subagent` 派出上下文完全隔離的獨立 Subagent（`evidence-retriever`、`fact-auditor` 等），全程受 `.agents/rules/01_fact_grounding_and_bilingual.md` 與 `.agents/rules/03_multi_agent_governance.md` 治理約束。
- **最小可行試跑範圍與現況（Pilot Scope — 已完成驗證）：** 已選定第二章「2.1 媒介化跨群體接觸、擬社會互動與對中國整體好感之關聯」（Schiappa et al., 2005；Banas et al., 2020；Wang & Cheng, 2017），完成獨立檢索員寫入 `03_drafts/_evidence_list.md`、HITL Gate 1 核可、以及完全隔離之 `fact-auditor` 獨立反查產出 `03_drafts/_audit_report.md`（3/3 `[通過]`、`[疑似錯引]` 歸零，並成功揪出 3 項撰稿細微精準度提醒與舊卡片事實落差）。
- **下一階段實戰驗收指標（對接 107 頁最新論文稿）：**
  1. 待補入 `01_papers/missing_papers_checklist.md` 中高優先缺漏文獻（特別是 Riek et al., 2006、Gerbner & Gross, 1976、Schwarz et al., 1991）後，派出隔離檢索與稽核雙代理逐一清零論文中的黃色 `【需查證】` 標記。
  2. 所有進入正式論文的引文與數據必須 100% 直查 `01_papers/extracted_text/` 原檔並達成 `[疑似錯引]` 歸零。
