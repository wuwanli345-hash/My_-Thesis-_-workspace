import subprocess
import json
import sys

queries = [
    'cross-strait "risk perception"',
    '"cross-strait" "risk perception"',
    '"Taiwan Strait" "risk perception"',
    'cross-strait "perceived risk"',
    'cross-strait "geopolitical risk"',
    '兩岸 風險感知',
    '兩岸 風險認知',
    '台海 風險認知',
    'Taiwan "threat perception" China',
    'cross-strait "threat perception"'
]

cli_path = r"C:\Users\USER\.gemini\config\plugins\science\skills\literature_search_openalex\scripts\openalex_cli.py"

for q in queries:
    cmd = [
        "uv", "run", cli_path,
        "filter", "works",
        "--filter", f"title_and_abstract.search:{q}",
        "--per-page", "5",
        "--select", "id,title,publication_year,cited_by_count,doi"
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8")
    try:
        data = json.loads(res.stdout)
        count = data.get("meta", {}).get("count", 0)
        print(f"Query [{q}]: {count} matches")
        for item in data.get("results", [])[:3]:
            print(f"   - [{item.get('publication_year')}] {item.get('title')} (Citations: {item.get('cited_by_count')})")
    except Exception as e:
        print(f"Query [{q}] failed: {e}")
