"""
SCRIPTS/paper_retriever_mcp.py

學術論文語意倒排索引與向量檢索模組（Paper Retriever & Vector Indexing Module）
用途：
1. 掃描 01_papers/extracted_text/ 下的所有 Markdown 論文
2. 依據章節標題（#、##、###）與語意段落進行結構化切塊（Chunking）
3. 調用 sentence-transformers 模型計算語意向量嵌入（Dense Embeddings）
4. 建立倒排索引庫並儲存至 01_papers/vector_index.json
5. 提供向量語意相似度檢索函式 search_index_data(query, top_k)

支援：
- literature_workflow_mcp.py 統一整合調用（build_index_data, search_index_data）
- 命令列獨立執行模式：python SCRIPTS/paper_retriever_mcp.py build / search
"""

import os
import sys
import json
import re
import math
from pathlib import Path
from typing import List, Dict, Any, Optional, Tuple
from datetime import datetime

# 確保 Windows 終端輸出為 UTF-8
if sys.stdout.encoding != 'utf-8':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except Exception:
        pass

# 定位專案根目錄
CURRENT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = CURRENT_DIR.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))
os.chdir(PROJECT_ROOT)

# 大小寫相容處理
try:
    import SCRIPTS as scripts
    sys.modules['scripts'] = scripts
except ImportError:
    pass

# 定義目錄常數（優先偵測大寫目錄，相容小寫目錄）
def get_papers_dir() -> Path:
    if (PROJECT_ROOT / "01_PAPERS").exists():
        return PROJECT_ROOT / "01_PAPERS"
    return PROJECT_ROOT / "01_papers"

PAPERS_DIR = get_papers_dir()
EXTRACTED_TEXT_DIR = PAPERS_DIR / "extracted_text"
INDEX_FILE = PAPERS_DIR / "vector_index.json"

# 預設嵌入模型（輕量、高速、學術檢索通用）
DEFAULT_MODEL_NAME = "all-MiniLM-L6-v2"

# 快取全域模型實例避免重複載入
_GLOBAL_MODEL = None


def get_embedding_model(model_name: str = DEFAULT_MODEL_NAME):
    """延遲載入 SentenceTransformer 模型"""
    global _GLOBAL_MODEL
    if _GLOBAL_MODEL is not None:
        return _GLOBAL_MODEL

    try:
        from sentence_transformers import SentenceTransformer
        print(f"[載入中] 正在初始化語意向量模型：{model_name} ...", file=sys.stderr)
        _GLOBAL_MODEL = SentenceTransformer(model_name)
        return _GLOBAL_MODEL
    except ImportError:
        print("[警告] 未檢測到 sentence_transformers 套件，請先執行 pip install sentence-transformers", file=sys.stderr)
        return None
    except Exception as e:
        print(f"[警告] 載入模型 {model_name} 時發生異常：{e}", file=sys.stderr)
        return None


def split_markdown_into_chunks(md_content: str, source_filename: str) -> List[Dict[str, Any]]:
    """
    將 Markdown 論文以章節標題（Heading）與自然段落為邊界進行結構化切塊。
    保留文章脈絡與章節所屬性。
    """
    lines = md_content.splitlines()
    chunks: List[Dict[str, Any]] = []

    current_section = "Abstract / Introduction"
    current_buffer: List[str] = []
    chunk_counter = 0

    heading_regex = re.compile(r"^(#{1,4})\s+(.+)$")

    def flush_buffer(section_name: str):
        nonlocal chunk_counter
        text = "\n".join(current_buffer).strip()
        if not text:
            return

        # 濾除非實質內容（如噪音提示、頁碼標籤等）
        if "系統已自動截斷後續 References" in text:
            return
        if len(text) < 40 and not any(c in text for c in "，。！？；.!?;"):
            return

        chunk_counter += 1
        chunk_id = f"{Path(source_filename).stem}_c{chunk_counter:03d}"
        chunks.append({
            "chunk_id": chunk_id,
            "source_paper": source_filename,
            "file": source_filename,
            "section": section_name,
            "content": text,
            "text": text,
            "length": len(text)
        })
        current_buffer.clear()

    for line in lines:
        stripped = line.strip()
        
        # 標題行判定
        h_match = heading_regex.match(stripped)
        if h_match:
            # 遇到新章節前，先將前面累積的段落封裝入塊
            flush_buffer(current_section)
            current_section = h_match.group(2).strip()
            continue

        # 空行或段落分界
        if not stripped:
            # 當累積文字超過 350 字元時分割為獨立塊，保持粒度均勻
            total_len = sum(len(x) for x in current_buffer)
            if total_len >= 350:
                flush_buffer(current_section)
        else:
            current_buffer.append(stripped)

    # 處理最後殘餘的段落
    flush_buffer(current_section)

    return chunks


def cosine_similarity(vec_a: List[float], vec_b: List[float]) -> float:
    """計算兩向量之餘弦相似度"""
    dot = 0.0
    norm_a = 0.0
    norm_b = 0.0
    for a, b in zip(vec_a, vec_b):
        dot += a * b
        norm_a += a * a
        norm_b += b * b
    if norm_a <= 0.0 or norm_b <= 0.0:
        return 0.0
    return dot / (math.sqrt(norm_a) * math.sqrt(norm_b))


def build_index_data(directory: Optional[Path] = None, output_path: Optional[Path] = None) -> Dict[str, Any]:
    """
    掃描 extracted_text/ 下的 Markdown 論文並建立向量索引庫
    """
    source_dir = directory or EXTRACTED_TEXT_DIR
    target_file = output_path or INDEX_FILE

    if not source_dir.exists():
        return {
            "status": "error",
            "message": f"找不到文本目錄：{source_dir}，請確認是否已執行 convert_pdfs_to_markdown 轉譯文獻。"
        }

    md_files = sorted(list(source_dir.glob("*.md")))
    if not md_files:
        return {
            "status": "warning",
            "message": f"在 {source_dir} 中未找到任何 .md 論文檔案。"
        }

    all_chunks: List[Dict[str, Any]] = []
    for f in md_files:
        try:
            with open(f, "r", encoding="utf-8", errors="ignore") as fp:
                content = fp.read()
            chunks = split_markdown_into_chunks(content, f.name)
            all_chunks.extend(chunks)
        except Exception as e:
            print(f"[讀取警告] 解析 {f.name} 失敗：{e}", file=sys.stderr)

    if not all_chunks:
        return {
            "status": "warning",
            "message": "未能自文獻文本中切分出任何有效段落區塊。"
        }

    # 載入模型並計算向量
    model = get_embedding_model()
    if model is None:
        return {
            "status": "error",
            "message": "sentence-transformers 模組尚未就緒，請檢查環境。"
        }

    print(f"[建立索引] 開始為 {len(md_files)} 篇論文切分出的 {len(all_chunks)} 個段落計算向量嵌入 ...", file=sys.stderr)
    texts = [c["content"] for c in all_chunks]
    
    # 批次計算 Embeddings
    try:
        embeddings = model.encode(texts, batch_size=32, show_progress_bar=False, normalize_embeddings=True)
    except Exception as e:
        return {
            "status": "error",
            "message": f"向量計算過程中發生錯誤：{e}"
        }

    # 將 Embedding 賦值給各 chunk
    for i, emb in enumerate(embeddings):
        all_chunks[i]["embedding"] = emb.tolist()

    # 結構化索引文件
    index_payload = {
        "metadata": {
            "version": "1.0.0",
            "created_at": datetime.now().isoformat(),
            "model_name": DEFAULT_MODEL_NAME,
            "total_papers": len(md_files),
            "total_chunks": len(all_chunks),
            "source_dir": str(source_dir)
        },
        "chunks": all_chunks
    }

    # 確保父目錄存在並存檔
    target_file.parent.mkdir(parents=True, exist_ok=True)
    with open(target_file, "w", encoding="utf-8") as fp:
        json.dump(index_payload, fp, ensure_ascii=False, indent=2)

    # 同步儲存 vector_embeddings.npz 供下游 topic_network_explorer 等模組使用
    try:
        import numpy as np
        npz_file = target_file.parent / "vector_embeddings.npz"
        np.savez_compressed(npz_file, embeddings=np.array(embeddings, dtype=np.float32))
        print(f"[向量存檔] 已成功儲存向量特徵至：{npz_file}", file=sys.stderr)
    except Exception as e:
        print(f"[警告] 儲存 vector_embeddings.npz 時發生異常：{e}", file=sys.stderr)

    return {
        "status": "success",
        "message": f"成功建立本地論文向量索引庫！收錄 {len(md_files)} 篇論文，共計 {len(all_chunks)} 個精華段落。",
        "total_papers": len(md_files),
        "total_chunks": len(all_chunks),
        "index_file": str(target_file)
    }


def search_index_data(query: str, top_k: int = 3, index_path: Optional[Path] = None) -> List[Dict[str, Any]]:
    """
    於本地論文索引庫中進行語意檢索，回傳最相關段落
    """
    target_file = index_path or INDEX_FILE
    if not target_file.exists():
        print(f"[提示] 索引檔不存在：{target_file}，請先執行 build 指令。", file=sys.stderr)
        return []

    try:
        with open(target_file, "r", encoding="utf-8") as fp:
            index_data = json.load(fp)
    except Exception as e:
        print(f"[錯誤] 讀取索引檔失敗：{e}", file=sys.stderr)
        return []

    chunks = index_data.get("chunks", [])
    if not chunks:
        return []

    model = get_embedding_model()
    if model is None:
        print("[錯誤] sentence-transformers 模組尚未就緒，無法執行語意檢索。", file=sys.stderr)
        return []

    try:
        query_vec = model.encode([query], normalize_embeddings=True)[0].tolist()
    except Exception as e:
        print(f"[錯誤] 計算查詢向量失敗：{e}", file=sys.stderr)
        return []

    # 計算相似度並排序
    results: List[Tuple[float, Dict[str, Any]]] = []
    
    # 支援簡易關鍵字重疊加權（混合檢索）
    query_keywords = [w.lower() for w in re.findall(r"\w+", query) if len(w) > 2]

    for c in chunks:
        emb = c.get("embedding")
        if not emb:
            continue
        sim = cosine_similarity(query_vec, emb)

        # 關鍵字微調加權（最多 +0.05）
        content_lower = c.get("content", "").lower()
        match_count = sum(1 for kw in query_keywords if kw in content_lower)
        if match_count > 0:
            sim += min(0.05, 0.015 * match_count)

        results.append((sim, c))

    # 由高至低排序
    results.sort(key=lambda x: x[0], reverse=True)

    top_hits: List[Dict[str, Any]] = []
    for score, chunk in results[:top_k]:
        top_hits.append({
            "source_paper": chunk.get("source_paper", chunk.get("file")),
            "file": chunk.get("source_paper", chunk.get("file")),
            "section": chunk.get("section", "內文段落"),
            "relevance_score": round(score, 4),
            "score": round(score, 4),
            "content": chunk.get("content", chunk.get("text")),
            "text": chunk.get("content", chunk.get("text")),
            "chunk_id": chunk.get("chunk_id", "")
        })

    return top_hits


# =====================================================================
# 命令列 CLI 進入點
# =====================================================================
def main():
    if len(sys.argv) > 1:
        cmd = sys.argv[1].lower()
        if cmd in ("build", "index"):
            res = build_index_data()
            print(json.dumps(res, ensure_ascii=False, indent=2))
        elif cmd in ("search", "query", "search_chunks"):
            q = sys.argv[2] if len(sys.argv) > 2 else "live streaming impulsive buying celebrity"
            top_k = int(sys.argv[3]) if len(sys.argv) > 3 else 3
            hits = search_index_data(q, top_k=top_k)
            print(json.dumps(hits, ensure_ascii=False, indent=2))
        else:
            print("使用方式（命令列模式）：")
            print("  python SCRIPTS/paper_retriever_mcp.py build          # 掃描 extracted_text 並建立向量索引")
            print("  python SCRIPTS/paper_retriever_mcp.py search [關鍵字] # 於論文索引庫中檢索最相關段落")
        return

    print("使用方式：")
    print("  python SCRIPTS/paper_retriever_mcp.py build")
    print("  python SCRIPTS/paper_retriever_mcp.py search \"查詢關鍵字\"")


if __name__ == "__main__":
    main()
