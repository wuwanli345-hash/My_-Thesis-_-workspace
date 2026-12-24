---
type: audit_report
audited_file: "03_drafts/_evidence_list.md"
auditor_role: "事實稽核與方法審稿人 (Fact Auditor & Method Critic)"
context_isolation: true
created_date: "2026-12-10"
---

# 隔離上下文事實稽核與方法審查報告（Audit Report）：第二章 2.1 節實證證據清單

> **稽核立場與獨立性聲明：** 本報告於與前手「實證檢索員」完全隔離之全新上下文中執行。稽核員不採信 `03_drafts/_evidence_list.md` 之自述核查結論，而是獨立透過 MCP 工具 `literature-workflow` 之 `search_paper_chunks`（全程使用英文學術關鍵詞）反查本機向量索引，並逐行比對 `01_papers/extracted_text/*.md` 原文全文與 `01_papers/vector_index.json` 實際 Chunk ID。

---

## 1. 總覽稽核摘要表（Overall Verdict Summary）

### 1.1 四態判定統計
- **`[通過]`**：**3 筆**（`[EV-01]`、`[EV-02]`、`[EV-03]`）
- **`[證據不足]`**：**0 筆**（註：個別條目均證據充足，惟 2.1 節整體文獻覆蓋度尚缺藍圖第 4 節指定之臺灣青年中國社群媒體實證文獻，詳見第 3.4 節與第 5 節）
- **`[疑似錯引]`**：**0 筆**（達成藍圖驗收指標「`[疑似錯引]` 歸零」）
- **`[推論過度]`**：**0 筆**

### 1.2 逐條稽核判定總表

| 證據編號 | 文獻來源（APA 7） | (a) 書目與 DOI | (b) 頁碼與 Chunk ID | (c) 逐字引文 | (d) 樣本與統計值 | (e) 測量與推論邊界 | 綜合四態判定 | 細微精準度／撰稿風險備註 |
| :---: | :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **`[EV-01]`** | Schiappa, Gregg, & Hewes (2005) | 吻合 | 吻合（註1） | 100% 吻合 | 100% 吻合 | 合理克制 | **`[通過]`** | 1. 漏列研究一無隨機對照組且採單樣本 $t$ 檢定之設計限制<br>2. 未提研究一 H3（先備接觸調節）不顯著（$p=.33\text{–}.70$） |
| **`[EV-02]`** | Banas, Bessarabova, & Massey (2020) | 吻合（註2） | 吻合 | 100% 吻合 | 100% 吻合 | 大致合理（註3） | **`[通過]`** | 1. 「單次接觸暴露時長」用詞微瑕（原文含跨週多集觀看，最高 561.6 分鐘）<br>2. H1 定位段並列 $r=-.26/-.21$ 時須重申其含負向接觸反向編碼（純正向為 $r=-.23$） |
| **`[EV-03]`** | Wang & Cheng (2017) | 吻合（註4） | 吻合 | 100% 吻合 | 100% 吻合 | 嚴謹明確 | **`[通過]`** | 1. 成功避開舊二手卡片錯誤 DOI 與誤植迴歸方法<br>2. 撰稿須留意 Table 2 遺漏值折損（$N=1,115\text{–}1,210$）及「對北京不友善」二元題不等同軍事／經濟威脅雙軌量表 |

> **註釋：**
> - 註 1：`[EV-01]` 輔助頁碼清單 `pp. 101, 103–104, 106, 108–112` 漏列 `p. 107`（研究二觀看 135 分鐘出處，原檔 `L219`），但摘要內文已正確標註 `pp. 106–109`。
> - 註 2：`[EV-02]` 忠實標註本機 OUP 預刊版頁碼 `1–41` 並附說明；本機總目錄 `01_papers/external_papers_catalog.md` 載有正式卷期頁碼 `46(2–3), 120–160`，定稿書目時可由 PI 決定是否更新為正式出版版次。
> - 註 3：`[EV-02]` 之 H1/RQ1 定位將小紅書預設為「以生活娛樂為主」而對照新聞之負向威脅框架，屬合理之理論推演假設，撰稿時須標明係待本研究問卷題材題項檢驗之情境區分，而非 Banas et al. (2020) 本身之實證發現。
> - 註 4：`[EV-03]` 卷期 `(2)` 未印於本機擷取文字檔頁首（原文僅印 `17 (2017), 233–243`），經稽核員核對 `01_papers/external_papers_catalog.md` 及 Cambridge Core 出版紀錄，確為 Volume 17, Issue 2（July 2017），書目無誤。

---

## 2. 逐條獨立反查明細（Item-by-Item Verification）

### 2.1 `[EV-01]` Schiappa, Gregg, & Hewes (2005)
- **比對原檔：** `01_papers/extracted_text/2005_Schiappa_Parasocial_Contact_Hypothesis.md`（全檔 `L1–L310`）與 `01_papers/vector_index.json`
- **(a) APA 書目與 DOI 查核：**
  - 原檔 `L1`：`Communication Monographs Vol. 72, No. 1, March 2005, pp. 92–115`
  - 原檔 `L3`：`The Parasocial Contact Hypothesis Edward Schiappa, Peter B. Gregg, & Dean E. Hewes`
  - 原檔 `L13`：`DOI: 10.1080/0363775052000342544`
  - **判定：** 完全吻合，APA 第七版格式正確。
- **(b) 頁碼與 Chunk ID 錨點查核：**
  - `2005_Schiappa_Parasocial_Contact_Hypothesis_c001`：索引章節為 `Abstract / Introduction`，對應原檔 `L1–L7`、`p. 92`（`L15` 起為 `p. 93`）。**吻合。**
  - `2005_Schiappa_Parasocial_Contact_Hypothesis_c021`：索引章節為 `The Parasocial Contact Hypothesis`，對應原檔 `L69–L75`、`p. 97`（`L65` 為 `p. 97` 頁眉，`L77` 起為 `p. 98`）。**吻合。**
  - `2005_Schiappa_Parasocial_Contact_Hypothesis_c070`：索引章節為 `Results`（Study 2 Results, `p. 108`, `L233–L235`）。**吻合。**
  - 細微缺失：輔助頁碼欄位寫 `pp. 101, 103–104, 106, 108–112`，略漏了 `p. 107`（研究二觀看 135 分鐘所在頁，`L219`）；但摘要第二點已正確寫為 `pp. 106–109`。
- **(c) 英文逐字引文比對：**
  - 摘錄 A（`p. 92`, `L5`）：逐字比對原檔 `L5`，起自 `"We propose a communication analogue..."` 至 `"...attributes of minority group categories."`，一字不差、無刪改或拼接。
  - 摘錄 B（`p. 97`, `L71`）：逐字比對原檔 `L71`，起自 `"We contend that parasocial contact..."` 至 `"...with minority group members."`，一字不差。
- **(d) 樣本數與統計檢定值核對：**
  - **研究一（`L129, L157, L169`）：** 總課程參與者 `174` 名大學生；無先前觀看經驗分析樣本前測 `n = 56`、後測 `n = 126`；ATG 前測 `M = 19.11, SD = 6.7`、後測 `M = 21.43, SD = 5.9`、`t(125) = 4.4, p < .001`；ATL 無顯著差異 `p = .21`。**100% 吻合。**
  - **研究二（`L213, L219, L235, L239, L243, L245`）：** 160 名大學生隨機分派至所羅門四組，觀看三集共 135 分鐘；前後測實驗組 ATG 前測 `M = 50.2, SD = 13.6` 升至後測 `M = 55.5, SD = 11.9`、`t(39) = 6.95, p < .001`；僅後測實驗組（`M = 55.9, SD = 13.3`）高於僅後測對照組（`M = 48.7, SD = 13.8`）、`t(78) = 2.4, p < .05`；群體屬性信念改變實驗組（`M = 30.5, SD = 16.2`）大於對照組（`M = 8.42, SD = 6.9`）、`t(78) = 7.9, p < .001`；信念改變與 ATG 變化相關 `r = .38, p < .05`；先備接觸調節低接觸組（`M = 6.58, SD = 5.3`）大於高接觸組（`M = 4.05, SD = 4.2`）、`t(37) = 1.65, p = .05`（單尾，p. 108）。**100% 吻合**（亦正確處理原檔 OCR 將負號轉為 `2:` 之情形，未受誤導）。
  - **研究三（`L259, L273, L283`）：** 61 名大學生隨機分派；實驗組 ATT 前測 `M = 41.5, SD = 17.5` 升至後測 `M = 47.5, SD = 15.7`、`t(30) = 6.0, p < .001`；對照組無顯著差異 `p = .30`；信念改變與態度改善相關 `r = .44, p < .05`。**100% 吻合。**
  - **結論機制（`p. 112, L301`）：** 三項研究均未發現不確定性降低與態度改變顯著相關，亦無法歸因單一因果機制。**吻合。**
- **(e) 繁中摘要與 H1/RQ1 定位合理性：**
  - 明確指出 2000 年代美國大學生、傳統電視節目、性少數外群體之情境邊界，對本研究 H1 採「正向統計關聯」之非因果表述，未越界宣稱小紅書因果效果。
  - **判定：`[通過]`**。

---

### 2.2 `[EV-02]` Banas, Bessarabova, & Massey (2020)
- **比對原檔：** `01_papers/extracted_text/2020_Banas_Mediated_Contact_and_Prejudice_Meta_Analysis.md`（`L1–L753`）與 `01_papers/vector_index.json`
- **(a) APA 書目與 DOI 查核：**
  - 原檔 `L5–L7`：`Meta-Analysis on Mediated Contact and Prejudice`；`John A. Banas, Elena Bessarabova & Zachary B. Massey`
  - 原檔 `L17`：`doi:10.1093/hcr/hqaa004`
  - 原檔 `L23`：`Human Communication Research 00 (2020) 1–41`
  - **判定：** 與本機入庫之預刊版全文完全吻合，且已誠實註明預刊版頁碼來源。
- **(b) 頁碼與 Chunk ID 錨點查核：**（核確認本檔粗體數字如 `**29**` 為該頁頁尾）
  - `2020_Banas_Mediated_Contact_and_Prejudice_Meta_Analysis_c077`：章節 `_H1: Overall effects of mediated contact on prejudice_`，對應原檔 `L588–L590`、`p. 29`（頁尾 `**29**` 在 `L600`）。**吻合。**
  - `2020_Banas_Mediated_Contact_and_Prejudice_Meta_Analysis_c083` 與 `c084`：章節 `**Hypotheses 3–5: The effects of theoretical moderators**`，對應原檔 `L627–L631`、`p. 30`（頁尾 `**30**` 在 `L633`）。**吻合。**
  - `2020_Banas_Mediated_Contact_and_Prejudice_Meta_Analysis_c090`：章節 `**Discussion**`，對應原檔 `L673`、`p. 32`（頁尾 `**32**` 在 `L679`）。**吻合。**
  - 輔助頁碼 `pp. 1, 8, 27, 29–31, 35` 逐一核對：摘要（`p. 1, L13`）、納入樣本與文獻規模（`p. 8, L159`）、白人比例與外群體分類（`pp. 27–28, L544–L558`）、中介路徑與 Table 2（`pp. 29–30, L596–L621`）、暴露時長與研究方法調節（`p. 31, L653–L657`）、調查法回憶偏差討論（`p. 35, L725`）。**全數吻合。**
- **(c) 英文逐字引文比對：**
  - 摘錄 A（`p. 29`, `L590`, `c077`）：與原文逐字完全一致（僅移除原檔 Markdown 斜體底線符號）。
  - 摘錄 B（`p. 30`, `L629` & `L631`, `c083` & `c084`）：兩段各自與原文逐字完全一致，無竄改或錯拼。
- **(d) 樣本數與統計檢定值核對：**
  - 文獻規模（`p. 1, L13`; `p. 8, L159`）：62 篇文獻（含研討會 `k = 4`、學位論文 `k = 5`）、79 個案例、`N = 21,857`、`M = 280.22, SD = 290.84`。**吻合**（註：原文於摘要與方法段載明 79 案例，但結果與各調節檢定實際分析數均為 `k = 78`，且 $21,857 / 78 = 280.22$，屬原論文自身筆誤；檢索員忠實分開呈現兩處數字，無誤植）。
  - 整體效應（`p. 29, L590`）：`r = -.26`, `95% CI [-.30, -.22]`, `Z = -11.29`, `p < .001`, `k = 78`, `Q[77] = 879.10, p < .001`。**100% 吻合**（註：原論文 Table 2 第 30 頁 `L619` 將 CI 下界印為 `-.31`，檢索員依正文 `L590` 採 `-.30`，屬合理作法）。
  - 正負向接觸（`p. 30, L629`）：正向 `r = -.23`, `95% CI [-.29, -.17]`, `p = .001`, `k = 42`；負向 `r = .31`, `95% CI [.24, .38]`, `p = .001`, `k = 26`；差異 `Q_B[1] = .92, p = .10`。**100% 吻合。**
  - 擬社會 vs. 替代接觸（`p. 30, L631`）：擬社會 `r = -.26`, `95% CI [-.31, -.21]`, `p = .001`, `k = 56`；替代 `r = -.26`, `95% CI [-.34, -.18]`, `p = .001`, `k = 22`；差異 `Q_B[1] = .00, p = .99`。**100% 吻合。**
  - 中介路徑（`pp. 29–30, L596–L598, Table 2`）：接觸—焦慮 `r = -.21, k = 18`（係數乘積 `-27.30, p < .001`）；接觸—同理心 `r = .26, k = 16`（係數乘積 `-21.67, p < .001`）；總效果 `-.26, p < .05`、間接效果 `-.15, p < .05`。**100% 吻合。**
  - 暴露時長與研究方法調節（`p. 31, L653, L657`）：時長 `k = 25`, `b = 0, SE = 0, Z = .75, p = .46`（原檔另報 `Q[1] = .56`）；方法 `Q_B[2] = 11.96, p = .003`，實驗法 `r = -.32 [-.37, -.27], p = .001, k = 41`、調查法 `r = -.21 [-.27, -.15], p = .001, k = 33`、田野研究 `r = -.08 [-.25, .09], p = .34, k = 4`。**100% 吻合。**
  - 樣本組成（`pp. 27–28, L544, L548`）：白人平均 74%；移民 `k = 27`、非裔 `k = 14`、性少數 `k = 12`、穆斯林 `k = 12`。**100% 吻合。**
- **(e) 繁中摘要與 H1/RQ1 定位合理性：**
  - 核心事實無錯引，但有兩處撰稿精度提醒：（1）摘要第 3 點將 `duration of exposure` 譯為「**單次**接觸暴露時長」略失精準（詳見第 3.2 節）；（2）對 H1 定位段直接以「擬社會接觸 `r = -.26` 與調查研究 `r = -.21`」佐證態度改善時，易使撰稿員忽略該兩數值係將負向接觸**反向編碼**合併後之絕對效應量（純正向接觸為 `r = -.23`）。
  - **判定：`[通過]`**（附精準度修正提醒，供撰稿階段嚴格遵循）。

---

### 2.3 `[EV-03]` Wang & Cheng (2017)
- **比對原檔：** `01_papers/extracted_text/2017_Wang_Taiwan_Citizens_Views_of_China_Cross_Strait.md`（全檔 `L1–L247`）與 `01_papers/vector_index.json`
- **(a) APA 書目與 DOI 查核：**
  - 原檔 `L1`：`Journal of East Asian Studies 17 (2017), 233–243 doi:10.1017/jea.2017.4`
  - 原檔 `L5–L7`：`T.Y. Wang and Su-feng Cheng`；`TAIWAN CITIZENS’ VIEWS OF CHINA: WHAT ARE THE EFFECTS OF CROSS-STRAIT CONTACTS?`
  - 補充查核：原檔頁首未印期號 `(2)`，但經查對 `01_papers/external_papers_catalog.md`（`L29`）與 Cambridge Core 正式目錄，確為 `17(2), 233–243`。
  - **關鍵肯定：** 本機既有二手閱讀卡片 `02_notes/cards/card_2017_Wang_Taiwan_Citizens_Views_of_China_Cross_Strait.md` 存在嚴重錯誤（將 DOI 誤植為 `10.1017/jea.2017.3`、將二元 Logit 迴歸誤寫為「多元序位迴歸模型」，且第 7 節英文引文並非原文逐字句）；檢索員未受二手卡片汙染，全數依據原檔校正為正確資訊。
- **(b) 頁碼與 Chunk ID 錨點查核：**
  - `2017_Wang_Taiwan_Citizens_Views_of_China_Cross_Strait_c003`：章節 `Abstract`，原檔 `L9–L11`、`p. 233`。**吻合。**
  - `2017_Wang_Taiwan_Citizens_Views_of_China_Cross_Strait_c025`：向量索引章節標籤確為承接前節之 `C O N T A C T A N D P R E J U D I C E`，對應原檔 `L101`（`MULTIVARIATE ANALYSIS` 節）與 Table 2（`L103–L134`）、`p. 239`。檢索員透明註明切塊標題承接特性。**吻合。**
  - `2017_Wang_Taiwan_Citizens_Views_of_China_Cross_Strait_c031`（`L148`, `p. 240`）與 `c033`（`L154`, `p. 241`）：章節 `C O N C L U S I O N`。**吻合。**
  - 輔助頁碼 `pp. 236, 238–239`（Table 1 在 `p. 236`，多變量變項說明在 `p. 238`，Table 2 在 `p. 239`）。**吻合。**
- **(c) 英文逐字引文比對：**
  - 摘錄 A（`p. 239`, `L101`, `c025`）：起自 `"Second, for forms of serious contact..."` 至 `"...to the Taipei government."`，逐字完全吻合。
  - 摘錄 B（`p. 240`, `L148`, `c031`）：起自 `"The important theoretical implication..."` 至 `"...individuals’ political views."`，逐字完全吻合。
- **(d) 樣本數與統計檢定值核對：**
  - **Table 1（`p. 236, L59–L72`）：** Cheng (2013) `N = 1,568`、Cheng (2014) `N = 1,517`；偶發接觸 `65.2%`（2013）／`83.4%`（2014）；擁有中國朋友 `39.7%`（2013）／`36.6%`（2014）；擁有中國工作夥伴 `15.8%`（2013）／`21.8%`（2014）。**100% 吻合。**
  - **Table 2（`p. 239, L103–L134`）：**
    - 模型分析樣本數：`N = 1,115`（對中國民眾印象良好）、`N = 1,196`（北京對臺灣人民友善）、`N = 1,210`（北京對臺北政府友善）。**100% 吻合。**
    - 偶發接觸：`Coef = -0.31, SE = 0.21, OR = 0.73`；`Coef = 0.40, SE = 0.22, OR = 1.49`；`Coef = -0.11, SE = 0.24, OR = 0.90`（皆不顯著）。**100% 吻合。**
    - 擁有中國朋友：`Coef = 0.86, SE = 0.14, p < .01, OR = 2.37`（`% OR Change = 137`）；`Coef = 0.14, SE = 0.15, OR = 1.15`（不顯著）；`Coef = 0.02, SE = 0.16, OR = 1.02`（不顯著）。**100% 吻合**（且避開原表將 `OR = 1.02` 之 `% OR Change` 誤印為 `(-2)` 的出版社排印瑕疵）。
    - 擁有中國工作夥伴：`Coef = 0.13, OR = 1.14`；`Coef = 0.26, OR = 1.30`；`Coef = -0.01, OR = 0.99`（皆不顯著；原表對應 `SE` 分別為 `0.16, 0.17, 0.19`，摘要未列 SE 屬無害精簡）。**100% 吻合。**
    - 控制變項（`L93`, Table 2）：臺灣認同／中國認同（參照組雙重認同）、泛藍／泛綠（參照組無政黨傾向）、客家、外省、大專以上、女性、年齡。**100% 吻合。**
- **(e) 繁中摘要與 H1/RQ1 定位合理性：**
  - 明確以粗體標示「重要使用界線」，嚴格區分 2013–2014 線下實體人際接觸與當代小紅書社群接觸，亦點出「中國民眾 vs. 北京政府」二元測量與本研究「對中國整體好感」語意差異量尺之差異，未產生跨情境推論過度。
  - **判定：`[通過]`**。

---

## 3. 客觀發現之潛在細微瑕疵與撰稿風險提醒（Methodological Nuances & Drafting Risks）

以下 5 項皆非足以構成 `[疑似錯引]` 之事實錯誤，但在後續「學術撰稿員」起草第二章 2.1 節時，若未加留意極易衍生方法論漏洞或口試委員質疑：

### 3.1 `[EV-01]` Schiappa et al. (2005) 的實驗設計與 H3 證據強度提醒
1. **研究一缺乏隨機對照組且採單樣本 $t$ 檢定：** Schiappa 等人（2005, p. 111, `L293`）坦言研究一受課程限制未能設置隨機對照組，且其 `t(125) = 4.4` 係將前測平均數（$n=56$）視為固定檢定值對全體後測樣本（$n=126$）執行**單樣本 $t$ 檢定**（`L169`），並非成對樣本比較。撰稿時切勿將研究一描述為嚴格隨機實驗。
2. **先備人際接觸調節（H3）於三研究間並不一致：** `_evidence_list.md` 僅節錄研究二支持 H3 之單尾邊緣顯著結果（`t(37) = 1.65, p = .05`, one-tailed），未提及**研究一於全部 10 組相關差異檢定中皆未支持 H3**（$p = .33\text{–}.70$, `p. 105, L175–L177`），且研究三因樣本幾乎無人認識男性異裝者而未檢定 H3。撰稿員以該文支撐本研究納入「赴中國經驗」控制變項時，應客觀表述為「部分研究（如研究二及作者先前 *Will & Grace* 調查）提示先備人際接觸可能調節擬社會接觸效果」，避免過度宣稱一致性。
3. **研究三變化量未與擬社會反應顯著相關：** 研究三中 ATT **分數增幅（gain scores）**與五項擬社會反應指標皆未達顯著（`no p < .17`, `p. 110, L275`），僅後測 ATT 總分呈顯著相關。引用其機制證據時宜保留此限定。

### 3.2 `[EV-02]` Banas et al. (2020) 的兩項精準度修正建議
1. **「單次接觸暴露時長」宜修正為「刺激／接觸暴露時長」：** `_evidence_list.md` 摘要第 3 點寫「單次接觸暴露時長（$k=25$）」，但原文（`p. 27, L526`）界定為 `duration of mediated contact` / `length of exposure`（`M = 43.79, Mdn = 10.00, SD = 111.87`，範圍 `0.75–561.6` 分鐘），涵蓋跨數週觀看多集影集之總時長（例如 Schiappa Study 1 達十集），並非全屬「單次」接觸。撰稿時請改為「接觸暴露時長」或「刺激暴露時長」。
2. **區隔「反向編碼合併效應量（$r = -.26$）」與「純正向接觸效應量（$r = -.23$）」：** `[EV-02]` 在 H1 定位段並列「擬社會接觸 $r = -.26$ 與調查研究 $r = -.21$」以支持態度改善，但該二數值係於將負向接觸**反向編碼**後合併計算之整體效應強度（`p. 29, L590`）；純正向媒介接觸之平均效應量應為 **`r = -.23`（`95% CI [-.29, -.17], k = 42`）**。撰稿時務必清楚區分，以免口試委員質疑誤讀統合分析方向。
3. **原典細微資訊透明化：** 若撰稿引用 Banas et al. (2020) 之案例數，請留意原文摘要與方法稱 79 案例（$N = 21,857$），但實際統計分析與各次組加總均為 `k = 78`（$21,857 / 78 = 280.22$）；此外，表 1 中其實包含兩筆德國大學生觀看中德學生互動之實驗案例（Mazziotta et al., 2011, `p. 18`），故精確說法應為「多數樣本為西方白人（平均 74%），且**缺乏兩岸地緣政治脈絡與演算法社群平台情境**」，而非暗示該統合分析完全沒有任何華人目標群體。

### 3.3 `[EV-03]` Wang & Cheng (2017) 的依變項界線與時代脈絡提醒
1. **依變項不等同雙軌威脅量表：** Table 2 之兩項北京政府依變項係測量「北京對臺灣人民／臺北政府是否友善」之二元編碼（1 = 友善，0 = 否則），並非多題項信效度驗證之「軍事威脅感知（Ya）」與「經濟威脅感知（Yb）」量表（雖結論 `p. 241, L156` 曾定性論及軍事威脅與經濟整合帶來的脆弱性憂慮）。撰稿銜接 RQ1 時須精準界定其為「對政治當局敵意／不友善之認知」，不得混同為雙軌威脅量表實證。
2. **多變量模型遺漏值折損與馬政府時代背景：** 2014 年總樣本 $N = 1,517$，但 Table 2 實際進入三組 Logit 模型之有效樣本為 $N = 1,115$、$1,196$、$1,210$（約折損 20%–26%）；且資料蒐集於 2013–2014 年兩岸交流高峰期（陸客來臺達 330 萬人次），撰稿對照當代臺灣青年於地緣緊張升高與演算法平台環境下之小紅書接觸時，應明確交代歷史脈絡差異。

### 3.4 2.1 節「整體文獻覆蓋度」缺口警示（對應藍圖第 4 節試跑規格）
- 查核 `02_notes/research_team_blueprint.md` 第 4 節（`L55`），第二章 2.1 節試跑範圍明定應涵蓋：`Schiappa et al., 2005、Banas et al., 2020、Wang & Cheng, 2017 與陳靜君、鄭中堂，2025 之跨篇張力`。
- 目前 `03_drafts/_evidence_list.md` 僅納入前 3 篇（`[EV-01]`–`[EV-03]`），**尚未建立「陳靜君、鄭中堂（2025）」**（本機已入庫：`01_papers/extracted_text/2025_Chen_Red_Social_Media_Disinformation_Z_Generation.md`）之實證條目 `[EV-04]`；亦尚未納入本機已入庫且直接探討東亞外國文化擬社會接觸之 `2025_Chen_Parasocial_but_Meaningful_Foreign_Culture.md` 或威權外國網紅說服之 `2026_Liang_Authoritarian_Persuasion_Foreign_Influencers.md`。
- 若僅憑 `[EV-01]`–`[EV-03]` 直接起草 2.1 節，將會出現「只有西方傳統媒體原典／統合分析＋2014 年臺灣實體接觸調查，卻完全缺乏當代臺灣青年中國社群媒體（小紅書／抖音）實證文獻」之結構缺口。

### 3.5 工作區既有二手卡片品質警示（系統性風險）
- 獨立反查意外發現，既有檔案 `02_notes/cards/card_2017_Wang_Taiwan_Citizens_Views_of_China_Cross_Strait.md` 存有三處明確錯誤：DOI 誤植為 `10.1017/jea.2017.3`（正確為 `.4`）、分析方法誤載為「多元序位迴歸模型」（正確為二元 Logit 迴歸）、且第 7 節所列英文引文並不存在於原文中。本次檢索員已嚴格落實「不沿用二手卡片、直查原檔」而免於受染，但建議 PI 於後續章節協作時，嚴禁任何代理單獨依賴 `02_notes/cards/` 撰寫數據或逐字引文。

---

## 4. 稽核員獨立英文檢索詞與程式核查紀錄

依據 `.agents/rules/01_fact_grounding_and_bilingual.md` 規範，本次稽核全程採純英文學術關鍵詞調用 MCP 工具 `literature-workflow` 之 `search_paper_chunks`（共 5 組獨立查詢，零中文查詢詞），並輔以唯讀 Python 指令核對 `01_papers/vector_index.json` 中 11 個 Chunk ID 之實際存在性與章節標籤：

| 次序 | 稽核反查目標 | 實際傳入 `search_paper_chunks` 之獨立英文查詢詞 | `top_k` | 關鍵反查命中與驗證結果 |
| :---: | :--- | :--- | :---: | :--- |
| 1 | 獨立反查 `[EV-01]` Schiappa et al. (2005) 摘要、三研究與統計結果 | `Schiappa Gregg Hewes parasocial contact hypothesis Six Feet Under Queer Eye Eddie Izzard prejudice reduction t test` | 5 | 命中 `2005_Schiappa_...md`（`Abstract / Introduction`、`Discussion`、`Measures`、`p. 98`）及 `2020_Banas_...md` 參考文獻，確認書目與 DOI |
| 2 | 獨立反查 `[EV-02]` Banas et al. (2020) 整體效應、正負向與異質性 | `Banas Bessarabova Massey meta-analysis mediated contact prejudice overall effect size positive negative parasocial vicarious heterogeneity` | 5 | 命中 `2020_Banas_...md`（`Discussion`、`_H1: Overall effects_`），逐數核對 `r = -.26`, `Z = -11.29`, `Q[77] = 879.10` |
| 3 | 獨立反查 `[EV-03]` Wang & Cheng (2017) 兩岸接觸分類與多變量分析 | `Wang Cheng Taiwan citizens views of China cross-Strait contacts casual contact Chinese friends working partner logit Beijing government` | 5 | 命中 `2017_Wang_...md`（標題、多變量分析前置段、Table 1 敘述、引言），核對偶發／嚴肅接觸定義 |
| 4 | 補充反查 `[EV-02]` 中介路徑、暴露時長與研究方法調節 | `Banas mediation model intergroup anxiety empathy duration of exposure research method experiment survey field study` | 5 | 命中 `2020_Banas_...md`（`_H2: Mediational model_`、Table 2、`Theoretical moderators`），核對 `r = -.21/.26` 與表 2 細節 |
| 5 | 補充反查 `[EV-03]` 結論段逐字引文與工作夥伴無效發現 | `Wang Cheng conclusion personal level contact not transferable political entity suppressing agent social bonds` | 5 | 命中 `2017_Wang_...md`（`CONCLUSION`、`Abstract`、`p. 240`），核對摘錄 B 逐字無誤 |

- **向量索引 Chunk ID 程式驗證（唯讀檢查 `01_papers/vector_index.json`）：** 全數 11 個標註之 Chunk ID（`Schiappa` 之 `c001/c021/c070`；`Banas` 之 `c077/c083/c084/c090`；`Wang` 之 `c003/c025/c031/c033`）皆 100% 存在且內容與 `_evidence_list.md` 摘錄吻合。
- **外部出版期號交叉確認：** 針對 `Wang & Cheng (2017)` 頁首未印出之期號 `(2)`，經比對 `01_papers/external_papers_catalog.md` 與 Cambridge Core 期刊頁，確認為 `Vol. 17, Issue 2`。

---

## 5. HITL Gate 2 呈報事項（待人類總主持人 PI 終局裁決）

依據 `02_notes/research_team_blueprint.md` 第 3.2 節與 `.agents/rules/03_multi_agent_governance.md` 第 3 節規範，本隔離稽核完成後**強制暫停於 HITL Gate 2**，敬請人類總主持人（PI）就以下 4 項裁決定調：

1. **三筆既有證據條目（`[EV-01]`–`[EV-03]`）核准狀態：**
   - 稽核結果為 **3 筆全數 `[通過]`、`[疑似錯引]` 歸零**。建議核准此三筆條目作為 2.1 節核心證據基礎，並要求撰稿員落實第 3.1–3.3 節之精準度修正（尤其將 Banas 2020 之「單次接觸暴露時長」改為「接觸暴露時長」、明確區隔反向編碼合併值 $r=-.26$ 與純正向值 $r=-.23$、以及不誇大 Schiappa 2005 研究一設計與 H3 一致性）。
2. **2.1 節是否於起草前補建 `[EV-04]`（陳靜君、鄭中堂，2025 等當代實證）？**
   - 因藍圖第 4 節原定 2.1 節應納入「陳靜君、鄭中堂（2025）」以補齊臺灣青年使用中國社群媒體之本土實證張力，請 PI 裁決：
     - **選項 A（建議）：** 退回實證檢索員補充 `[EV-04]`（陳靜君、鄭中堂，2025；可視需要併入 `Chen, 2025` 或 `Liang & McNamee, 2026`），通過隔離稽核後再進入 2.1 節撰稿。
     - **選項 B：** 維持現有 3 筆 `[EV-01]`–`[EV-03]` 作為最小可行試跑範圍，直接啟動「學術撰稿員」起草 2.1 節初稿，待第二輪再行擴充本土數位平台文獻。
3. **Banas et al. (2020) APA 7 書目版次選擇：**
   - 請 PI 裁定正式文獻清單係採本機 OUP 預刊版頁碼（`Advance online publication, 1–41`），或改列正式出版卷期頁碼（`*Human Communication Research*, *46*(2–3), 120–160`；若採正式卷期，文內引用本機頁碼時須留意頁碼對應）。
4. **舊二手卡片污染防範：**
   - 已查出 `02_notes/cards/card_2017_Wang_Taiwan_Citizens_Views_of_China_Cross_Strait.md` 含有錯誤 DOI、錯誤統計方法與非原文引文。請 PI 指示是否後續安排人工校正該卡片，並維持「所有證據清單一律直查 `01_papers/extracted_text/*.md` 原檔」之強制紀律。
