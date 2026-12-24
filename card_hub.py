"""
Streamlit 學術卡片中心 (Academic Literature Card Hub)
啟動指令: streamlit run card_hub.py
"""

import os
import json
import streamlit as st

st.set_page_config(
    page_title="學術卡片中心 | Thesis Literature Card Hub",
    page_icon="📚",
    layout="wide"
)

# 套用基礎樣式
st.markdown("""
<style>
    .card-box {
        padding: 18px 22px;
        border-radius: 10px;
        background-color: #f8f9fa;
        border-left: 5px solid #2b6cb0;
        margin-bottom: 16px;
        box-shadow: 0 1px 3px rgba(0,0,0,0.08);
    }
    .badge-cite {
        background-color: #e2e8f0;
        color: #2d3748;
        padding: 3px 8px;
        border-radius: 6px;
        font-size: 0.85em;
        font-weight: 600;
    }
    .badge-year {
        background-color: #ebf8ff;
        color: #2b6cb0;
        padding: 3px 8px;
        border-radius: 6px;
        font-size: 0.85em;
        font-weight: 600;
    }
</style>
""", unsafe_allow_html=True)

st.title("📚 學術卡片中心 (Academic Literature Card Hub)")
st.caption("基於 thesis_env 集中式虛擬環境所驅動之文獻分類卡片與檢索平台")

@st.cache_data
def load_categorized_papers():
    candidates = ["categorized_papers.json", "filtered_relevant_papers.json"]
    for path in candidates:
        if os.path.exists(path):
            with open(path, "r", encoding="utf-8") as f:
                data = json.load(f)
                if isinstance(data, dict):
                    return data
                elif isinstance(data, list):
                    return {"all": data}
    return {}

data = load_categorized_papers()

if not data:
    st.warning("⚠️ 尚未偵測到 `categorized_papers.json` 或 `filtered_relevant_papers.json`，請確認專案根目錄之資料檔。")
    st.stop()

# 側邊欄控制項
st.sidebar.header("🔍 文獻卡片篩選")

categories = list(data.keys())
selected_category = st.sidebar.selectbox("選擇主題分類", ["全部 (All)"] + [c.capitalize() for c in categories])
search_kw = st.sidebar.text_input("關鍵字檢索 (標題/摘要/作者)", "").strip().lower()
sort_by = st.sidebar.radio("排序依據", ["引用數 (由高至低)", "發表年份 (由新至舊)"])

# 資料扁平化與彙整
all_papers = []
if selected_category == "全部 (All)":
    for cat, plist in data.items():
        for p in plist:
            item = dict(p)
            item["_category"] = cat
            all_papers.append(item)
    # 去重
    seen_ids = set()
    unique_papers = []
    for p in all_papers:
        pid = p.get("id") or p.get("doi") or p.get("title")
        if pid not in seen_ids:
            seen_ids.add(pid)
            unique_papers.append(p)
    all_papers = unique_papers
else:
    raw_cat = selected_category.lower()
    all_papers = [dict(p, _category=raw_cat) for p in data.get(raw_cat, [])]

# 關鍵字過濾
filtered = []
for p in all_papers:
    title = (p.get("title") or "").lower()
    abstract = (p.get("abstract") or "").lower()
    authors = (p.get("authors") or "").lower()
    venue = (p.get("venue") or "").lower()
    if not search_kw or (search_kw in title or search_kw in abstract or search_kw in authors or search_kw in venue):
        filtered.append(p)

# 排序
if sort_by == "引用數 (由高至低)":
    filtered.sort(key=lambda x: x.get("citations") or 0, reverse=True)
else:
    filtered.sort(key=lambda x: x.get("year") or 0, reverse=True)

# 頂部指標
col1, col2, col3 = st.columns(3)
col1.metric("目前檢視文獻卡片數", f"{len(filtered)} 篇")
col2.metric("涵蓋文獻主題分類", f"{len(categories)} 個")
total_cites = sum(p.get("citations") or 0 for p in filtered)
col3.metric("累積被引用總數", f"{total_cites} 次")

st.divider()

# 卡片渲染
if not filtered:
    st.info("查無符合條件的文獻卡片，請嘗試放寬關鍵字或切換分類。")
else:
    for idx, p in enumerate(filtered, 1):
        title = p.get("title", "無標題")
        doi_url = p.get("doi") or p.get("url") or p.get("id") or "#"
        year = p.get("year", "N/A")
        citations = p.get("citations", 0)
        venue = p.get("venue", "未知刊物/研討會")
        authors = p.get("authors", "作者未註明")
        abstract = p.get("abstract", "無提供摘要")
        cat_badge = p.get("_category", "").capitalize()

        with st.container():
            st.markdown(f"""
            <div class="card-box">
                <span class="badge-year">{year}</span>
                <span class="badge-cite">Citations: {citations}</span>
                <span style="background-color:#fed7d7;color:#9b2c2c;padding:3px 8px;border-radius:6px;font-size:0.85em;font-weight:600;">{cat_badge}</span>
                <h4 style="margin-top:8px;margin-bottom:4px;"><a href="{doi_url}" target="_blank" style="text-decoration:none;color:#2c5282;">{idx}. {title}</a></h4>
                <p style="color:#4a5568;font-size:0.95em;margin-bottom:6px;">👤 <b>作者:</b> {authors} | 🏛️ <b>出處:</b> {venue}</p>
            </div>
            """, unsafe_allow_html=True)
            with st.expander(f"📄 展開閱讀摘要 ({title[:40]}...)"):
                st.write(abstract)
                st.caption(f"連結: {doi_url}")
