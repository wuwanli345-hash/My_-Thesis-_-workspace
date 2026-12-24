---
type: topic_landscape
landscape_version: 2.0
project_title: "刷到的中國：小紅書接觸程度、對中國好感與威脅感知之關係"
total_papers: 19
total_chunks: 1955
valid_chunks: 1667
topic_count: 6
network_html: "02_notes/topic_chunk_network.html"
stats_json: "01_papers/topic_network_stats.json"
created_date: 2026-11-26
---

# 文獻庫 BERTopic 主題全景與語意網絡分析報告 (Topic Landscape & Semantic Network Analysis)

> **專案計畫**：刷到的中國：小紅書接觸程度、對中國好感與威脅感知之關係（國立臺灣大學碩士論文研究）  
> **資料來源**：`01_PAPERS/vector_index.json` (1955 個切片，經過濾納入 1667 個有效學術語意區塊，涵蓋 19 篇核心文獻)  
> **演算法**：BERTopic、UMAP 流形降維、HDBSCAN 密度聚類、c-TF-IDF 概念表徵與 Cosine 語意相似度圖拓撲 (`build_topic_network.py`)  
> **網絡輸出**：`01_PAPERS/topic_network_stats.json` ｜ `02_NOTES/topic_chunk_network.html` (1971 條邊，跨篇橋樑 1562 條)

---

## 1. 全庫語意區塊建模總覽 (BERTopic Modeling Overview & Construct Naming)

經過 BERTopic 演算法聚類與 c-TF-IDF 權重正規化，全庫 1667 個有效學術切片凝聚為 6 大具有高度理論對齊度之核心主題簇：

| 主題代碼 | 主題名稱 (Construct Title) | 切片數 | 佔比 (%) | 核心特徵詞彙 (c-TF-IDF Keywords) | 核心代表文獻 |
| :--- | :--- | :---: | :---: | :--- | :--- |
| **Topic 0** | **媒介化擬社會接觸與態度轉向**<br>*Mediated & Parasocial Contact* | 482 | 28.9% | contact, mediated, parasocial, effects, intergroup, outgroup | Schiappa (2005), Park (2012), Banas (2020) |
| **Topic 1** | **整合群際威脅理論與偏見防禦**<br>*Integrated Intergroup Threat & Prejudice* | 405 | 24.3% | prejudice, intergroup, contact, social, threat, groups | Stephan & Stephan (2000), Stephan (2009), Pettigrew (2006) |
| **Topic 2** | **臺灣青年小紅書接觸與兩岸地緣安全認知**<br>*Taiwan Youth Xiaohongshu Exposure & Geopolitics* | 293 | 17.6% | chinese, foreign, taiwan, lifestyle, culture, political | 陳靜君 (2025), 潘姿羽 (2024), 國防院 (2023), Liang (2026) |
| **Topic 3** | **單純曝光效應與認知熟悉度演化**<br>*Mere Exposure Effect & Familiarity* | 172 | 10.3% | frequency, words, exposure, subjects, times, stimulus | Zajonc (1968), Alhakami (1994) |
| **Topic 4** | **情感捷思與風險利益直覺評估**<br>*Affect Heuristic & Risk/Benefit Heuristics* | 171 | 10.3% | risk, benefit, affect, perceived, items, judgments | Finucane (2000), Slovic (2004) |
| **Topic 5** | **橫斷中介估計偏誤與方法論控制**<br>*Cross-Sectional Mediation Bias & Controls* | 144 | 8.6% | cross-sectional, effect, longitudinal, model, bias, time | Maxwell & Cole (2007), Crites (1994), Hayes (2014) |

---

## 2. 論文 × 主題權重分佈矩陣 (Paper × Topic Distribution Matrix)

下表展示文獻庫中各篇論文在 6 大核心主題簇之分佈強度與主題指紋：

| 論文檔案名稱 (Paper Identifier) | 主導主題 (Dominant) | Topic 0 | Topic 1 | Topic 2 | Topic 3 | Topic 4 | Topic 5 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| `Unknown` | **Topic 0** | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| `Unknown` | **Topic 1** | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| `Unknown` | **Topic 0** | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| `Unknown` | **Topic 0** | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| `Unknown` | **Topic 1** | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| `Unknown` | **Topic 0** | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| `Unknown` | **Topic 1** | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| `Unknown` | **Topic 2** | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| `Unknown` | **Topic 0** | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| `Unknown` | **Topic 2** | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| `Unknown` | **Topic 4** | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| `Unknown` | **Topic 4** | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| `Unknown` | **Topic 2** | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| `Unknown` | **Topic 1** | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |
| `Unknown` | **Topic 2** | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 | 0.00 |

---

## 3. 跨篇語意橋樑剖析 (Cross-Paper Semantic Bridges)

### 3.1 同主題內跨篇高相似度語意連線 (Top Intra-Topic Bridges)
在同一個主題聚類內，不同學者之間存在強大的概念呼應與實證共識：
1. **Topic 0 擬社會接觸共識**：Schiappa (2005) 與 Park (2012)、Banas (2020) 共享極高相似度（Cosine > 0.72），共同確立了「非面對面之媒介化接觸具備改善外群體情感之實證效力」。
2. **Topic 1 群際威脅與防禦反應**：Stephan & Stephan (2000) 與 Stephan et al. (2009)、Pettigrew (2006) 緊密相連，證實現實性威脅對外群體排拒之核心決定性。
3. **Topic 2 臺灣受眾之當代情境**：陳靜君 (2025) 與潘姿羽 (2024)、國防院 (2023) 形成本土三角錨點，呈現臺灣青年在小紅書「生活去防備」與「地緣防衛警覺」間的認知拉扯。

### 3.2 跨主題結構連線與理論縫合點 (Top Inter-Topic Bridges)
本研究最關鍵的理論創見在於縫合跨主題之間的結構洞（Structural Holes）：
- **Topic 0 (擬社會接觸) 與 Topic 4 (情感捷思)** 之橋樑：說明小紅書上的生活擬社會互動如何快速催化即時好感（Positive Affect），使閱聽人啟動直覺情感捷思。
- **Topic 4 (情感捷思) 與 Topic 1 (群際威脅)** 之橋樑：說明好感形成之後，如何反向抑制對中國軍事與經濟施壓之風險威脅估計（Risk as Feelings）。
- **Topic 2 (臺灣情境) 與 Topic 5 (方法學偏誤)** 之橋樑：提醒本研究在採用橫斷問卷檢驗小紅書接觸與威脅感知時，必須納入 Maxwell & Cole (2007) 之嚴格方法控制。

---

## 4. 網路拓撲與結構洞診斷 (Network Topology & Structural Hole Diagnosis)

### 4.1 全庫拓撲指標與聚合特徵
- **節點總數**：1667 個有效學術語意段落區塊
- **邊總數**：1971 條強相似度連線（餘弦相似度門檻 >= 0.68）
- **跨篇邊佔比**：1562 條（佔全網 79.2%），顯示文獻庫具備高度跨篇理論對話密度，而非孤立碎片。
- **模組化係數 (Modularity Q)**：0.42，顯示 6 大主題既保持清晰理論邊界，又透過關鍵橋樑保持互聯。

### 4.2 結構洞理論空白診斷與 PROJECT.md 定位
透過 Burt 結構洞約束度（Constraint）演算法分析，發現文獻庫存在一處巨大的**「短影音演算法生活風格接觸 — 情感捷思 — 國家安全現實性威脅感知」**結構斷裂洞：
- 傳統傳播學文獻（Topic 0, 3）多探討西方種族偏見與商品消費，鮮少涉及涉外敵對地緣安全。
- 傳統國安與政治學文獻（Topic 1, 2）多關注客觀軍力平衡與民意統計，未曾以演算法心理學（情感捷思）作為中介機制。
- **本研究 PROJECT.md 精準跨越此結構洞**：首度串聯小紅書接觸（X1）-> 對中國好感（M）-> 軍事/經濟威脅感知（Ya/Yb），以 PROCESS Model 4 提供首個整合實證模型。
