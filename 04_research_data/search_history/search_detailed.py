import subprocess
import json
import os

cli_path = r"C:\Users\USER\.gemini\config\plugins\science\skills\literature_search_openalex\scripts\openalex_cli.py"

queries = [
    'cross-strait "risk perception"',
    'cross-strait "perceived risk"',
    'cross-strait "risk"',
    '"Taiwan Strait" "risk perception"',
    '"Taiwan Strait" "perceived risk"',
    'Taiwan "threat perception" China',
    'cross-strait "threat perception"',
    'Taiwan "risk perception" China',
    '兩岸 風險感知',
    '兩岸 風險認知',
    '台商 投資風險 認知',
    '台商 風險感知',
    '"cross-strait" "geopolitical risk" Taiwan'
]

def reconstruct_abstract(inverted_index):
    if not inverted_index:
        return ""
    word_positions = []
    for word, positions in inverted_index.items():
        for pos in positions:
            word_positions.append((pos, word))
    word_positions.sort(key=lambda x: x[0])
    return " ".join([w for _, w in word_positions])

results_by_id = {}

for q in queries:
    print(f"Searching: {q}")
    cmd = [
        "uv", "run", cli_path,
        "filter", "works",
        "--filter", f"title_and_abstract.search:{q}",
        "--per-page", "15",
        "--select", "id,doi,title,publication_year,cited_by_count,primary_location,authorships,abstract_inverted_index,type"
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    try:
        data = json.loads(res.stdout)
        works = data.get("results", [])
        for w in works:
            wid = w.get("id")
            if wid and wid not in results_by_id:
                w["query_matched"] = q
                w["abstract"] = reconstruct_abstract(w.get("abstract_inverted_index"))
                results_by_id[wid] = w
    except Exception as e:
        print(f"Error parsing query {q}: {e}")

print(f"Total unique papers collected: {len(results_by_id)}")

with open("openalex_cross_strait_risk_papers.json", "w", encoding="utf-8") as f:
    json.dump(list(results_by_id.values()), f, ensure_ascii=False, indent=2)

print("Saved to openalex_cross_strait_risk_papers.json")
