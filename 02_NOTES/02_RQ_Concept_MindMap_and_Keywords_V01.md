# 核心研究問題（RQ1~RQ6）概念心智圖與多維度中英文關鍵字庫（V0.1 依據版）

本文件依據 `PROJECT_V.01.md` 規範之最新研究架構進行編修。
工作題目：**「中國社群平台生活風格內容接觸與臺灣青年全民防衛參與意願之關聯」**

---

## 一、 V0.1 版重大架構與概念調整說明

相較於先前的舊版規格，`PROJECT_V.01.md` 確立了以下關鍵學術規範與模型調整：
1. **中介變項精準化（M1 定位）**：
   - 統一採用「**中國日常熟悉感**（Subjective Familiarity with Chinese Daily Life）」，指對中國城市環境、青年生活、飲食消費、校園職場、語言符號及日常社會情境的主觀不陌生感。
   - **嚴格區分**：「文化接近性（Cultural Proximity）」為內容選擇的理論視角；「文化親近感（Cultural Affinity）」涉及好感或情感認同，**不**與「日常熟悉感」混用，目前亦不列為正式中介變項。
2. **研究問題（RQs）結構微調**：
   - **RQ3 調整為前段中介**：檢驗「生活風格內容接觸（X） $\to$ 中國日常熟悉感（M1） $\to$ 兩岸風險感知（M2）」。
   - **RQ4 確立為風險中介**：檢驗「生活風格內容接觸（X） $\to$ 兩岸風險感知（M2） $\to$ 全民防衛參與意願（Y）」。
   - **RQ5 為序列中介鏈**：檢驗完整序列路徑 $X \to M1 \to M2 \to Y$。
   - **RQ6 為後段調節**：檢驗官方國防資訊信任（W）對 $M2 \to Y$ 之調節作用。
3. **拒絕預設因果與結果方向**：
   - 不得預設接觸生活風格內容必然降低風險感知或降低防衛意願；保留「去威脅化鈍化效果」與「制度對比警覺效果」之雙向探索性檢定。
   - 橫斷面問卷研究僅能說明「統計關聯、間接效果與調節效果」，不得推論因果關係。

---

## 二、 全域概念心智圖與理論模型（Mermaid）

### 1. 全景概念心智樹狀圖（Flowchart LR 結構樹）

```mermaid
flowchart LR
    Root(("中國社群與全民防衛意願 V0.1"))

    %% 主幹分支 RQs
    Root --- RQ1["RQ1: 內容接觸情形"]
    Root --- RQ2["RQ2: 變項間關聯網絡"]
    Root --- RQ3["RQ3: 前段中介檢驗"]
    Root --- RQ4["RQ4: 風險感知中介"]
    Root --- RQ5["RQ5: 序列中介鏈結"]
    Root --- RQ6["RQ6: 官方信任調節"]
    Root --- CTRL["控制變項群"]

    %% RQ1 子節點
    RQ1 --- RQ1_1["平台載體: 小紅書、抖音、TikTok"]
    RQ1 --- RQ1_2["接觸樣態: 一般使用時長 vs 特定生活內容接觸量"]
    RQ1 --- RQ1_3["推播模式: 演算法被動推薦 vs 主動搜尋"]
    RQ1 --- RQ1_4["內容範疇: 飲食旅遊、美妝穿搭、職場校園、實用技巧"]

    %% RQ2 子節點
    RQ2 --- RQ2_1["雙變量相關分析: Pearson 與 Spearman"]
    RQ2 --- RQ2_2["核心變項共變方向初探: X, M1, M2, Y"]

    %% RQ3 子節點
    RQ3 --- RQ3_1["前段路徑: X 到 M1 到 M2"]
    RQ3 --- RQ3_2["媒介化跨群體接觸: 生活經驗延伸為日常熟悉感"]
    RQ3 --- RQ3_3["日常熟悉感對衝突風險預測效果"]

    %% RQ4 子節點
    RQ4 --- RQ4_1["風險中介路徑: X 到 M2 到 Y"]
    RQ4 --- RQ4_2["保護動機理論 PMT: 威脅評估角色"]
    RQ4 --- RQ4_3["知覺嚴重性與知覺易感性之驅動"]

    %% RQ5 子節點
    RQ5 --- RQ5_1["序列路徑: X 到 M1 到 M2 到 Y"]
    RQ5 --- RQ5_2["去威脅化假說: 熟悉生活降低衝突預期"]
    RQ5 --- RQ5_3["制度警覺假說: 觀察體制差異提升防衛動機"]
    RQ5 --- RQ5_4["統計檢定: Hayes PROCESS Model 6"]

    %% RQ6 子節點
    RQ6 --- RQ6_1["後段調節路徑: M2 x W 到 Y"]
    RQ6 --- RQ6_2["高官方信任: 危機感有效引導為防衛行動"]
    RQ6 --- RQ6_3["低官方信任: 危機感引發無力感或失敗主義"]
    RQ6 --- RQ6_4["統計檢定: Hayes PROCESS Model 14"]

    %% 控制變項子節點
    CTRL --- CTRL_1["國防議題涉入程度"]
    CTRL --- CTRL_2["服役身分與經驗: 區分狀態、役別與曾否服役"]
    CTRL --- CTRL_3["基本人口變項: 性別、年齡、教育程度"]
```

---

### 2. 理論模型概念架構圖（Clean Flowchart）

```mermaid
flowchart TD
    X["自變項 (X): 生活風格內容接觸<br>(特定內容接觸 vs 一般平台使用)"]
    M1["第一中介 (M1): 中國日常熟悉感<br>(對生活/城市/符號之主觀不陌生感)"]
    M2["第二中介 (M2): 兩岸風險感知<br>(知覺嚴重性與知覺易感性)"]
    Y["依變項 (Y): 全民防衛參與意願<br>(民防/防護/社會韌性參與)"]
    W["調節變項 (W): 官方國防資訊信任<br>(官方兩岸與國防資訊之可信度)"]
    CTRL["控制變項: 國防議題涉入度、服役身分與經驗、人口變項"]

    X -->|"路徑 a1 (RQ3, RQ5)"| M1
    M1 -->|"路徑 d21 序列中介 (RQ3, RQ5)"| M2
    M2 -->|"路徑 b2 (RQ4, RQ5)"| Y
    X -->|"直接路徑 c_prime"| Y
    X -->|"路徑 a2 (RQ4)"| M2
    M1 -->|"路徑 b1"| Y

    W -.->|"調節路徑 W (RQ6)"| Y
    M2 -.->|"交互作用項 M2 x W (RQ6)"| Y

    CTRL -.-> Y
    CTRL -.-> M2
```

---

## 三、 6 大核心研究問題（RQ1 ~ RQ6）概念向度剖析

### RQ1（內容接觸情形）
> **研究問題：** 臺灣青年接觸中國社群平台生活風格內容的程度與樣態為何？

* **概念內涵：** 測量受試者在小紅書、抖音與 TikTok 上，接觸中國日常生活、城市經驗、青年文化、消費方式及生活實踐相關內容的程度。
* **操作要點（依 V0.1 規範）：**
  1. **區分平台使用 vs. 內容接觸：** 不能只問「每天用小紅書多久」，必須區分「一般平台使用」與「生活風格內容（美食、美妝、旅遊、職場）的特定接觸程度」。
  2. **接觸模式：** 演算法被動推薦串流（For You / 首頁推薦）瀏覽 vs. 主動輸入關鍵字搜尋。
  3. **互動層次：** 單向觀看、點讚收藏、留言評論、轉傳分享。

```mermaid
flowchart LR
    subgraph RQ1_Scope["RQ1: 生活風格內容接觸向度"]
        direction TB
        P["平台載體區分"] --> P1["小紅書 (RED)"]
        P --> P2["抖音 (Douyin) 與 TikTok"]
        M["接觸面向與型態"] --> M1["一般平台使用時長與頻率"]
        M --> M2["特定生活風格內容接觸量"]
        M --> M3["演算法被動推播 vs 主動搜尋"]
        C["內容主題範疇"] --> C1["飲食消費與城市探店"]
        C --> C2["美妝時尚與穿搭風格"]
        C --> C3["校園生活與青年職場經驗"]
        C --> C4["生活技巧與實用科普"]
    end
```

---

### RQ2（變項間關聯）
> **研究問題：** 生活風格內容接觸、中國日常熟悉感、兩岸風險感知與全民防衛參與意願之間具有何種關聯？

* **概念內涵：** 檢驗各核心變項間之雙變量統計關聯（Pearson $r$ / Spearman $\rho$），檢視變項間是否存在顯著共變。
* **關聯探索矩陣：**
  - $X \leftrightarrow M1$：生活風格內容接觸與中國日常熟悉感之相關性。
  - $M1 \leftrightarrow M2$：日常熟悉感與兩岸風險感知（雙向探索：熟悉感是否淡化風險，抑或因觀察社會差異而提升警覺）。
  - $M2 \leftrightarrow Y$：兩岸風險感知與全民防衛意願（保護動機威脅評估假說檢驗）。
  - $X \leftrightarrow Y$：生活風格內容接觸與全民防衛參與意願之總關聯。

```mermaid
flowchart TD
    subgraph RQ2_Scope["RQ2: 核心變項雙變量關聯網絡"]
        X["X: 生活風格內容接觸"] ---|"r_X_M1"| M1["M1: 中國日常熟悉感"]
        M1 ---|"r_M1_M2 (雙向無預設)"| M2["M2: 兩岸風險感知"]
        M2 ---|"r_M2_Y (保護動機檢驗)"| Y["Y: 全民防衛參與意願"]
        X ---|"r_X_M2"| M2
        X ---|"r_X_Y (總關聯)"| Y
        M1 ---|"r_M1_Y"| Y
    end
```

---

### RQ3（前段中介效果）
> **研究問題：** 中國日常熟悉感是否在生活風格內容接觸與兩岸風險感知之間形成統計上的中介效果？

* **概念內涵：** 檢驗前段中介模型 $X \to M1 \to M2$。生活風格接觸是否透過建立對對岸日常社會的不陌生感，進而關聯到對兩岸衝突風險的判斷。
* **理論視角：** 媒介化跨群體接觸（Mediated Intergroup Contact）延伸。透過日常片段接觸建立的熟悉感，如何重構個體對地緣政治情勢的風險評估架構。

```mermaid
flowchart LR
    subgraph RQ3_Scope["RQ3: 中國日常熟悉感之前段中介路徑"]
        X["生活風格內容接觸 (X)"] -->|"路徑 a1"| M1["中國日常熟悉感 (M1)"]
        M1 -->|"路徑 d21 (前段中介核心)"| M2["兩岸風險感知 (M2)"]
        X -->|"直接效果 a2"| M2
    end
```

---

### RQ4（風險感知中介效果）
> **研究問題：** 兩岸風險感知是否在生活風格內容接觸與全民防衛參與意願之間形成統計上的中介效果？

* **概念內涵：** 檢驗中介路徑 $X \to M2 \to Y$。探討生活風格接觸是否直接與兩岸安全威脅感知產生關聯，並進一步轉化為防衛行動參與意願。
* **理論視角：** 保護動機理論（PMT）之威脅評估（知覺嚴重性與知覺易感性）。

```mermaid
flowchart LR
    subgraph RQ4_Scope["RQ4: 兩岸風險感知之中介路徑"]
        X["生活風格內容接觸 (X)"] -->|"路徑 a2"| M2["兩岸風險感知 (M2)"]
        M2 -->|"路徑 b2"| Y["全民防衛參與意願 (Y)"]
        X -->|"直接效果 c_prime"| Y
    end
```

---

### RQ5（序列中介效果）
> **研究問題：** 中國日常熟悉感與兩岸風險感知是否依序在生活風格內容接觸與全民防衛參與意願之間形成統計上的序列中介效果？

* **概念內涵：** 檢驗完整序列中介鏈 $X \to M1 \to M2 \to Y$（Hayes PROCESS Model 6）。
* **機制探索（無預設方向）：**
  - **路徑一（去威脅化/心理距離縮減假設）：** 接觸生活風格內容 ($X$) $\to$ 提高日常熟悉度 ($M1$) $\to$ 覺得兩岸生活接近、降低軍事衝突預期 ($M2 \downarrow$) $\to$ 減弱防衛參與動機 ($Y \downarrow$)。
  - **路徑二（制度警覺/認知衝突假設）：** 接觸生活內容 ($X$) $\to$ 深入了解日常生活細節 ($M1$) $\to$ 意識到兩岸在治理模式、言論審查與公民權利的本質落差 ($M2 \uparrow$) $\to$ 提升保護自身社會與防衛參與的意願 ($Y \uparrow$)。

```mermaid
flowchart LR
    subgraph RQ5_Scope["RQ5: 完整序列中介傳遞模型 (Hayes Model 6)"]
        X["生活風格接觸 (X)"] -->|"a1"| M1["中國日常熟悉感 (M1)"]
        M1 -->|"d21 (關鍵序列傳遞)"| M2["兩岸風險感知 (M2)"]
        M2 -->|"b2"| Y["全民防衛參與 (Y)"]
        
        X -->|"a2"| M2
        M1 -->|"b1"| Y
        X -->|"c_prime (直接效果)"| Y
    end
```

---

### RQ6（資訊信任調節效果）
> **研究問題：** 官方國防資訊信任是否調節兩岸風險感知與全民防衛參與意願之間的關係？

* **概念內涵：** 檢驗調節效果 $M2 \times W \to Y$ 及有調節的中介（Moderated Mediation, Hayes Model 14）。
* **作用機制分析：**
  - **高官方信任：** 當青年對國防部與官方安全資訊具有較高信任時，兩岸風險感知能有效被引導、轉化為對全民防衛行動（民防培訓、應變物資整備、社區韌性）的投入。
  - **低官方信任：** 當青年對官方資訊缺乏信任時，即便感知到台海高風險，也可能轉化為「無力感」、「避險逃離」或「失敗主義」，無法有效催化防衛意願。

```mermaid
flowchart TD
    subgraph RQ6_Scope["RQ6: 官方國防資訊信任調節模型 (Hayes Model 14)"]
        M2["兩岸風險感知 (M2)"] --> Y["全民防衛參與意願 (Y)"]
        W["官方國防資訊信任 (W)"] -->|"調節作用 (M2 x W)"| Y
        
        subgraph Interaction_Slopes["調節效應理論機制"]
            H["高官方資訊信任: 風險感知有效轉化為防衛行動 (積極動員)"]
            L["低官方資訊信任: 風險感知無法促發防衛行動 (失敗主義/無力感)"]
        end
    end
```

---

## 四、 多維度中英文關鍵字群（Search Keyword Matrix V0.1）

嚴格呼應 `PROJECT_V.01.md` 概念界定（強調「中國日常熟悉感」而非「文化親近感」；強調「生活風格特定內容接觸」而非單純使用時長）：

| 維度代號 | 維度名稱 | 中文關鍵字（Chinese Keywords） | 英文關鍵字（English Keywords） | 適用之 RQs |
| :--- | :--- | :--- | :--- | :--- |
| **Dim-1** | **社群平台與生活風格內容接觸**<br>*(自變項 X)* | 中國社群平台、小紅書、抖音、TikTok、生活風格內容、生活日常、飲食消費、城市經驗、流行時尚、美妝穿搭、校園生活、職場經驗、演算法推播、媒介接觸、青年媒體使用 | Chinese social media, Xiaohongshu, RED, Douyin, TikTok, lifestyle content, everyday life practices, urban experience, consumption culture, algorithmic curation, media exposure, social media consumption, Taiwanese youth | RQ1, RQ2, RQ3, RQ4, RQ5 |
| **Dim-2** | **中國日常熟悉感與跨群體接觸**<br>*(第一中介 M1)* | 中國日常熟悉感、生活情境熟悉度、社會不陌生感、媒介化跨群體接觸、流行文化符號、生活語境、心理距離、擬社會接觸 | Everyday life familiarity, subjective familiarity with China, familiarity with Chinese daily life, mediated intergroup contact, everyday social contexts, linguistic symbols, psychological distance, parasocial contact | RQ2, RQ3, RQ5 |
| **Dim-3** | **兩岸風險感知與威脅評估**<br>*(第二中介 M2)* | 兩岸風險感知、知覺嚴重性、知覺易感性、台海危機、地緣政治威脅、安全威脅評估、衝突風險、保護動機理論、威脅評估 | Cross-Strait risk perception, perceived severity, perceived susceptibility, Taiwan Strait crisis, geopolitical threat, security threat appraisal, conflict risk, Protection Motivation Theory (PMT), threat appraisal | RQ2, RQ3, RQ4, RQ5, RQ6 |
| **Dim-4** | **全民防衛參與意願與社會韌性**<br>*(依變項 Y)* | 全民防衛參與意願、防護準備、民防參與、社會韌性行動、社區防衛、民防培訓、緊急應變準備、防衛意圖 | All-out defense participation willingness, civil defense participation, civil defense preparedness, social resilience, community defense, emergency preparedness, protective behavior, defense intentions | RQ2, RQ4, RQ5, RQ6 |
| **Dim-5** | **官方國防資訊信任與傳播**<br>*(調節變項 W)* | 官方國防資訊信任、政府資訊可信度、國防部發布、官方訊息信任、國防傳播、危機溝通、軍事資訊信賴度 | Trust in official defense information, government source credibility, Ministry of National Defense (MND), official message credibility, defense communication, crisis communication, public trust in military | RQ6 |
| **Dim-6** | **統計方法與分析模型**<br>*(方法學)* | 序列中介效果、前段中介、後段調節、有調節的中介、結構方程模型、橫斷面調查、Bootstrap 拔靴法、Hayes PROCESS 模型 (Model 4, 6, 14) | Serial mediation, sequential mediation, moderated mediation, conditional indirect effect, Hayes PROCESS macro (Model 4, Model 6, Model 14), structural equation modeling (SEM), cross-sectional survey, bootstrapping | RQ3, RQ4, RQ5, RQ6 |

---

## 五、 學術資料庫進階檢索策略與檢索式（Boolean Query Strings）

### 1. 國際英文權威資料庫（Web of Science / Scopus / SSCI / Communication Source）
* **檢索式 A（社群生活風格接觸 $\to$ 日常熟悉感與跨群體印象）：**
  ```text
  ("Chinese social media" OR "Xiaohongshu" OR "RED" OR "Douyin" OR "TikTok")
  AND ("lifestyle content" OR "everyday life" OR "urban life" OR "cultural consumption")
  AND ("familiarity" OR "perceived familiarity" OR "mediated contact" OR "intergroup contact")
  AND ("Taiwan" OR "cross-strait")
  ```
* **檢索式 B（威脅評估 $\to$ 防衛參與與民防韌性）：**
  ```text
  ("threat appraisal" OR "risk perception" OR "perceived severity" OR "geopolitical risk")
  AND ("all-out defense" OR "civil defense" OR "defense participation" OR "societal resilience" OR "emergency preparedness")
  AND ("Taiwan" OR "cross-strait")
  ```
* **檢索式 C（官方資訊信任 $\to$ 風險溝通與動員轉化）：**
  ```text
  ("risk perception" OR "threat")
  AND ("trust in government" OR "source credibility" OR "official information" OR "defense communication")
  AND ("defense willingness" OR "protective action" OR "civic engagement")
  ```

### 2. 臺灣學術資料庫（Airiti Library 華藝線上圖書館 / 臺灣博碩士論文系統）
* **中文檢索式 1（生活風格接觸與日常熟悉）：**
  ```text
  (小紅書 OR 抖音 OR TikTok OR 中國社群平台) 
  AND (生活風格 OR 日常生活 OR 熟悉感 OR 跨群體接觸) 
  AND (臺灣青年 OR 大學生)
  ```
* **中文檢索式 2（兩岸風險與全民防衛）：**
  ```text
  (兩岸風險 OR 台海危機 OR 威脅評估 OR 安全威脅) 
  AND (全民防衛 OR 民防 OR 防護準備 OR 社會韌性) 
  AND (參與意願 OR 臺灣青年)
  ```
* **中文檢索式 3（官方國防資訊信任與防衛）：**
  ```text
  (國防資訊 OR 官方資訊 OR 國防部 OR 國軍) 
  AND (信任 OR 可信度) 
  AND (全民防衛 OR 防衛意願 OR 兩岸風險)
  ```

---

## 六、 針對 11 月論文口試之理論對話與方法宣告策略

1. **嚴守「中國日常熟悉感（M1）」概念邊界：**
   - 審查委員常質疑：「看小紅書只是休閒，怎麼能代表認同中國或親近中國？」
   - **應對論述：** 本研究明確區分「日常熟悉感（Cognitive Familiarity）」與「文化親近感（Affinity / Cultural Proximity）」。受試者僅是對飲食、城市景觀與語言流行梗感到「不陌生」，這純屬知覺上的熟悉，並不等同於文化好感或政治認同。
2. **無預設因果與結果方向之雙向假說：**
   - 審查委員常質疑：「接觸軟性內容一定會讓人喪失防衛心嗎？」
   - **應對論述：** 本研究為橫斷面關聯研究，不作因果推論。在理論上同時回顧「去威脅化效應」與「制度警覺效應」，採取雙尾探索性假說檢驗，由實證資料說話。
3. **保護動機理論（PMT）之參考架構宣告：**
   - 審查委員常質疑：「PMT 有自我效能與因應效能，你的模型完整嗎？」
   - **應對論述：** 本研究以 PMT 之「威脅評估（知覺嚴重性與易感性）」為兩岸風險感知的概念參照，並以「官方資訊信任」作為體制溝通的調節變項，非完整檢驗 PMT 決策模型。
