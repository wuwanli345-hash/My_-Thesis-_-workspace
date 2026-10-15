# 核心研究問題（RQ1~RQ6）概念心智圖與多維度中英文關鍵字庫

本文件依據 `PROJECT.md` 規範之研究主題：「**中國社群平台生活風格內容接觸與臺灣青年全民防衛參與意願之關聯：文化熟悉感與兩岸風險感知的序列中介效果及官方國防資訊信任的調節作用**」進行概念架構展開、標準心智圖繪製與文獻檢索關鍵字矩陣規劃。

---

## 一、 全域概念心智圖（Mermaid Mindmap & Flowchart）

### 1. 核心研究問題全景心智圖（標準樹狀心智圖）

```mermaid
flowchart LR
    Root(("兩岸社群與全民防衛意願"))

    %% 主幹分支 RQs
    Root --- RQ1["RQ1: 平台接觸與使用型態"]
    Root --- RQ2["RQ2: 核心變項關聯網絡"]
    Root --- RQ3["RQ3: 文化親近感單中介"]
    Root --- RQ4["RQ4: 兩岸風險感知單中介"]
    Root --- RQ5["RQ5: 序列中介鏈結模型"]
    Root --- RQ6["RQ6: 官方資訊信任調節"]
    Root --- CTRL["控制變項群"]

    %% RQ1 分支
    RQ1 --- RQ1_1["平台載體: 小紅書、抖音、TikTok"]
    RQ1 --- RQ1_2["接觸深度: 瀏覽時長、互動頻率、演算法依賴"]
    RQ1 --- RQ1_3["內容範疇: 美食旅遊、美妝時尚、職場生活"]

    %% RQ2 分支
    RQ2 --- RQ2_1["雙變量相關檢驗: Pearson 與 Spearman"]
    RQ2 --- RQ2_2["核心變項雙變量關聯矩陣"]

    %% RQ3 分支
    RQ3 --- RQ3_1["媒介化跨群體接觸視角"]
    RQ3 --- RQ3_2["路徑: X 到 M1 到 Y"]

    %% RQ4 分支
    RQ4 --- RQ4_1["保護動機理論 PMT 威脅評估"]
    RQ4 --- RQ4_2["路徑: X 到 M2 到 Y"]

    %% RQ5 分支
    RQ5 --- RQ5_1["序列傳遞: a1 到 d21 到 b2"]
    RQ5 --- RQ5_2["去威脅化 vs 制度警覺雙向假說"]
    RQ5 --- RQ5_3["Hayes PROCESS Model 6"]

    %% RQ6 分支
    RQ6 --- RQ6_1["調節路徑: M2 x W 到 Y"]
    RQ6 --- RQ6_2["高信任催化動員 vs 低信任無力感"]
    RQ6 --- RQ6_3["Hayes PROCESS Model 14"]

    %% 控制變項分支
    CTRL --- CTRL_1["服役身分與役期經驗"]
    CTRL --- CTRL_2["國防議題涉入程度"]
    CTRL --- CTRL_3["基本人口統計變項"]
```

---

### 2. 理論模型概念架構圖（結構路徑圖）

```mermaid
flowchart TD
    X["自變項 (X): 中國社群生活風格內容接觸"]
    M1["第一中介 (M1): 文化親近感與熟悉感"]
    M2["第二中介 (M2): 兩岸風險感知"]
    Y["依變項 (Y): 全民防衛參與意願"]
    W["調節變項 (W): 官方國防資訊信任"]
    CTRL["控制變項: 服役身分、國防涉入度、人口變項"]

    X -->|"路徑 a1 (RQ3, RQ5)"| M1
    M1 -->|"路徑 d21 序列傳遞 (RQ5)"| M2
    M2 -->|"路徑 b2 (RQ4, RQ5)"| Y
    X -->|"直接效果 c_prime"| Y
    X -->|"路徑 a2 (RQ4)"| M2
    M1 -->|"路徑 b1 (RQ3)"| Y

    W -.->|"調節效果 W (RQ6)"| Y
    M2 -.->|"交互作用 M2 x W (RQ6)"| Y

    CTRL -.-> Y
    CTRL -.-> M2
```

---

## 二、 6 大核心研究問題（RQ1 ~ RQ6）逐項剖析與子架構

### RQ1（平台接觸情形）
> **研究問題：** 臺灣青年接觸小紅書、抖音／TikTok 等中國社群平台生活風格內容的程度與使用型態為何？

* **概念內涵：** 探討非政治性生活風格內容的「接觸頻率」、「單次時長」、「互動程度」及「偏好主題」。區分主動搜尋與演算法被動推播。
* **操作向度：**
  1. 平台覆蓋度（小紅書、抖音、TikTok 之持有率與使用頻率）
  2. 內容偏好向度（飲食旅遊、美妝穿搭、影視流行梗、校園職場、生活技巧）
  3. 接觸深度（閱聽時長、按讚收藏、分享轉發、留言互動）
  4. 演算法依賴度（首頁推薦流瀏覽比例 vs. 主動搜尋特定議題）

```mermaid
flowchart LR
    subgraph RQ1_Scope["RQ1: 平台生活風格接觸與使用型態"]
        direction TB
        A["使用載體"] --> A1["小紅書 (Xiaohongshu)"]
        A --> A2["抖音與 TikTok"]
        B["接觸深度與模式"] --> B1["接觸頻率與時長"]
        B --> B2["互動行為 (按讚/收藏/轉發)"]
        B --> B3["演算法推薦依賴度"]
        C["生活風格內容類型"] --> C1["流行時尚與美妝穿搭"]
        C --> C2["美食品鑑與旅遊探店"]
        C --> C3["校園職場日常與迷因"]
        C --> C4["生活技巧與實用科普"]
    end
```

---

### RQ2（變項間關聯）
> **研究問題：** 中國社群平台生活風格內容接觸、文化親近感、兩岸風險感知與全民防衛參與意願之間具有何種關聯？

* **概念內涵：** 檢驗核心變項間之雙變量相關性（Pearson $r$ / Spearman $\rho$），驗證共變關係，為後續迴歸與中介檢定建立基準。
* **重點檢驗矩陣：**
  - $X \leftrightarrow M1$：預期生活風格接觸與文化親近感呈顯著正相關。
  - $M1 \leftrightarrow M2$：文化親近與兩岸風險感知（雙向假說爭點：負向鈍化 vs. 制度警覺）。
  - $M2 \leftrightarrow Y$：兩岸風險感知與全民防衛意願（保護動機威脅評估，預期正相關）。
  - $X \leftrightarrow Y$：生活風格接觸與全民防衛意願之總關聯。

```mermaid
flowchart TD
    subgraph RQ2_Scope["RQ2: 四大核心變項雙變量關聯網絡"]
        X["X: 平台生活風格內容接觸"] ---|"r_X_M1 (預期正相關)"| M1["M1: 文化親近感"]
        M1 ---|"r_M1_M2 (雙向爭議探索)"| M2["M2: 兩岸風險感知"]
        M2 ---|"r_M2_Y (保護動機正相關)"| Y["Y: 全民防衛參與意願"]
        X ---|"r_X_M2 (關聯初探)"| M2
        X ---|"r_X_Y (總效果關聯)"| Y
        M1 ---|"r_M1_Y (外溢關聯)"| Y
    end
```

---

### RQ3（文化親近感之中介效果）
> **研究問題：** 文化親近感是否在中國社群平台生活風格內容接觸與全民防衛參與意願之間形成統計上的中介效果？

* **概念內涵：** 檢驗單中介路徑 $X \to M1 \to Y$。分析軟性日常文化接觸是否藉由提升對彼岸之文化好感，進而對臺灣本土防衛動員態度產生間接影響。
* **理論視角：** 文化親近性理論（Straubhaar, 1991）與媒介化跨群體接觸理論（Harwood, 2010）。

```mermaid
flowchart LR
    subgraph RQ3_Scope["RQ3: 文化親近感單中介模型 (Hayes Model 4)"]
        X["生活風格內容接觸 (X)"] -->|"路徑 a1"| M1["文化親近感 (M1)"]
        M1 -->|"路徑 b1"| Y["全民防衛參與意願 (Y)"]
        X -->|"直接效果 c1_prime"| Y
    end
```

---

### RQ4（兩岸風險感知之中介效果）
> **研究問題：** 兩岸風險感知是否在中國社群平台生活風格內容接觸與全民防衛參與意願之間形成統計上的中介效果？

* **概念內涵：** 檢驗單中介路徑 $X \to M2 \to Y$。探討生活風格內容接觸是否直接關聯青年對台海局勢的安全威脅判斷，進而啟動防衛保護動機。
* **理論視角：** 保護動機理論（PMT, Rogers, 1975）之威脅評估（Threat Appraisal）。

```mermaid
flowchart LR
    subgraph RQ4_Scope["RQ4: 兩岸風險感知單中介模型 (Hayes Model 4)"]
        X["生活風格內容接觸 (X)"] -->|"路徑 a2"| M2["兩岸風險感知 (M2)"]
        M2 -->|"路徑 b2"| Y["全民防衛參與意願 (Y)"]
        X -->|"直接效果 c2_prime"| Y
    end
```

---

### RQ5（序列中介效果）
> **研究問題：** 文化親近感與兩岸風險感知是否依序在中國社群平台生活風格內容接觸與全民防衛參與意願之間形成序列中介效果？

* **概念內涵：** 檢驗核心鏈結路徑 $X \to M1 \to M2 \to Y$（Hayes PROCESS Model 6）。
* **作用路徑：**
  1. 青年頻繁接觸小紅書、抖音生活內容（$X$）；
  2. 提升語言、審美與庶民生活之文化親近感（$M1$）；
  3. 文化親近改變青年對兩岸地緣政治與衝突風險的感知（$M2$，檢定去威脅化鈍化效果 vs. 制度對比警覺效果）；
  4. 風險感知的高低進一步傳遞至全民防衛動員與民防參與意願（$Y$）。

```mermaid
flowchart LR
    subgraph RQ5_Scope["RQ5: 序列中介傳遞模型 (Hayes Model 6)"]
        X["生活風格接觸 (X)"] -->|"路徑 a1"| M1["文化親近感 (M1)"]
        M1 -->|"路徑 d21 (序列關鍵鏈)"| M2["兩岸風險感知 (M2)"]
        M2 -->|"路徑 b2"| Y["全民防衛參與 (Y)"]
        
        M1 -->|"路徑 b1"| Y
        X -->|"路徑 a2"| M2
        X -->|"直接效果 c_prime"| Y
    end
```

---

### RQ6（官方資訊信任之調節效果）
> **研究問題：** 官方國防資訊信任是否調節兩岸風險感知與全民防衛參與意願之間的關係？

* **概念內涵：** 檢驗調節效果 $M2 \times W \to Y$ 以及有調節的中介（Moderated Mediation, Hayes Model 14）。
* **機制假說：**
  - **高官方信任：** 青年若高度信任國防部與政府發布之防衛資訊，其兩岸危機感能有效轉化為具體民防訓練與動員配合意願（正向斜率顯著）。
  - **低官方信任：** 青年若對官方國防資訊缺乏信任，高危機感易演變為「失敗主義」或逃避心態，難以轉化為參與意願（斜率平緩或微弱）。

```mermaid
flowchart TD
    subgraph RQ6_Scope["RQ6: 官方國防資訊信任調節模型 (Hayes Model 14)"]
        M2["兩岸風險感知 (M2)"] --> Y["全民防衛參與意願 (Y)"]
        W["官方國防資訊信任 (W)"] -->|"調節作用 (M2 x W)"| Y
        
        subgraph Interaction_Logic["調節效應機制解析"]
            H["高官方信任: 危機感有效催化防衛行動 (有效動員)"]
            L["低官方信任: 危機感轉化受阻 (失敗主義與無力感)"]
        end
    end
```

---

## 三、 多維度中英文關鍵字群（Search Keyword Matrix）

為利於後續第二章文獻探討檢索（SSCI、Scopus、Airiti 華藝線上圖書館、臺灣博碩士論文加值系統），建立 6 大維度中英文關鍵字矩陣：

| 維度代號 | 維度名稱 | 中文關鍵字（Chinese Keywords） | 英文關鍵字（English Keywords） | 適用之 RQs |
| :--- | :--- | :--- | :--- | :--- |
| **Dim-1** | **社群平台與日常內容接觸**<br>*(Independent Variable)* | 中國社群平台、小紅書、抖音、TikTok、生活風格內容、生活日常、美食旅遊、流行美妝、演算法推播、媒介使用與接觸、青年媒體使用型態 | Chinese social media, Xiaohongshu, RED, Douyin, TikTok, lifestyle content, lifestyle videos, everyday life practices, food and travel, algorithmic curation, media exposure, social media consumption, Taiwanese youth | RQ1, RQ2, RQ3, RQ4, RQ5 |
| **Dim-2** | **文化親近與跨群體接觸**<br>*(Mediator 1)* | 文化親近性、文化熟悉感、文化吸引力、媒介化跨群體接觸、流行語吸收、心理距離、外群體好感、次文化認同、非政治性交往 | Cultural proximity, cultural affinity, cultural familiarity, mediated intergroup contact, linguistic assimilation, psychological distance, outgroup liking, parasocial contact, cross-strait cultural exchange | RQ2, RQ3, RQ5 |
| **Dim-3** | **安全情勢與風險認知**<br>*(Mediator 2)* | 兩岸風險感知、地緣政治威脅、台海危機、軍事衝突風險、認知威脅、危機意識、戰爭可能性評估、保護動機理論、威脅評估 | Cross-Strait risk perception, geopolitical threat, Taiwan Strait crisis, military conflict risk, perceived threat, crisis consciousness, war probability assessment, Protection Motivation Theory (PMT), threat appraisal | RQ2, RQ4, RQ5, RQ6 |
| **Dim-4** | **防衛態度與公民抵抗韌性**<br>*(Dependent Variable)* | 全民防衛參與意願、防衛意志、民防訓練、後勤應變、心理防衛、公民韌性、抵抗意願、自我防衛承諾、國防參與 | All-out defense, all-out defense mobilization, willingness to defend, combat willingness, civil defense participation, disaster preparedness, psychological defense, civic resilience, national defense engagement | RQ2, RQ3, RQ4, RQ5, RQ6 |
| **Dim-5** | **官方傳播與體制信任**<br>*(Moderator)* | 官方國防資訊信任、政府信任、國防部傳播、制度信任、官方訊息可信度、防衛溝通、危機溝通、公眾信任 | Trust in official defense information, institutional trust, government credibility, defense communication, Ministry of National Defense (MND), source credibility, crisis communication, public trust in military | RQ6 |
| **Dim-6** | **統計方法與中介調節模型**<br>*(Methodology)* | 序列中介效果、有調節的中介、調節效應、結構方程模型、Bootstrap 拔靴法、交叉橫斷面調查、Hayes PROCESS 模型 | Serial mediation, sequential mediation, moderated mediation, conditional indirect effect, Hayes PROCESS macro (Model 4, Model 6, Model 14), structural equation modeling (SEM), bootstrapping | RQ3, RQ4, RQ5, RQ6 |

---

## 四、 學術資料庫進階檢索式（Boolean Query Strings）

### 1. 國際英文資料庫（Web of Science / Scopus / Communication & Mass Media Complete）
* **檢索策略 A（平台接觸與文化/跨群體心理）：**
  ```text
  ("Chinese social media" OR "Xiaohongshu" OR "RED" OR "Douyin" OR "TikTok")
  AND ("lifestyle content" OR "everyday life" OR "cultural consumption")
  AND ("cultural proximity" OR "cultural affinity" OR "mediated contact" OR "intergroup contact")
  AND ("Taiwan" OR "cross-strait")
  ```
* **檢索策略 B（威脅評估與防衛意圖）：**
  ```text
  ("threat appraisal" OR "risk perception" OR "geopolitical crisis" OR "war risk")
  AND ("willingness to fight" OR "willingness to defend" OR "civil defense" OR "all-out defense" OR "civic resilience")
  AND ("Taiwan" OR "youth")
  ```
* **檢索策略 C（官方信任調節與危機溝通）：**
  ```text
  ("risk perception" OR "threat")
  AND ("institutional trust" OR "trust in government" OR "source credibility" OR "defense communication")
  AND ("defense willingness" OR "protective behavior" OR "civic action")
  ```

### 2. 臺灣中文資料庫（Airiti 華藝線上圖書館 / 臺灣期刊論文索引 / 臺灣博碩士論文加值系統）
* **檢索式 1（社群使用與文化認同）：**
  ```text
  (小紅書 OR 抖音 OR TikTok OR 中國社群平台) 
  AND (文化親近 OR 文化熟悉 OR 跨群體接觸 OR 流行文化) 
  AND (臺灣青年 OR 大學生 OR 青少年)
  ```
* **檢索式 2（兩岸風險與防衛動員）：**
  ```text
  (兩岸風險 OR 台海危機 OR 戰爭威脅 OR 威脅評估) 
  AND (全民防衛 OR 防衛意願 OR 民防 OR 抵抗意志) 
  AND (臺灣青年 OR 公民參與)
  ```
* **檢索式 3（官方國防信任與溝通）：**
  ```text
  (國防信任 OR 政府信任 OR 國防部 OR 官方資訊) 
  AND (全民防衛 OR 防衛意願 OR 兩岸風險)
  ```

---

## 五、 口試準備之理論對話決策重點

1. **雙向假說之辯證（針對 RQ5 / $M1 \to M2$）：**
   - 文獻探討中須客觀並陳「去威脅化效應」（接觸生活日常引發好感，降低危機感）與「制度警覺效應」（觀察生活細節差異反而提高風險辨識），設定雙尾檢定以提升學術中立性。
2. **保護動機理論（PMT）之邊界宣告（針對 RQ4 / RQ6）：**
   - 本研究聚焦於「威脅評估」與「外部體制信任（因應評估之代理變項）」，並非檢驗完整 PMT，需於計畫書中明確宣告此理論邊界。
3. **官方信任的調節意義（針對 RQ6）：**
   - 官方國防信任在此扮演將「潛在焦慮/風險」轉化為「建設性防衛參與」的催化劑，可結合政治信任與危機溝通文獻強化論述。
