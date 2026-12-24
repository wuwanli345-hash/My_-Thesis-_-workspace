import json

with open("openalex_cross_strait_risk_papers.json", "r", encoding="utf-8") as f:
    papers = json.load(f)

# Helper to format paper
def format_paper(p):
    authors = []
    for a in p.get("authorships", []):
        author_obj = a.get("author", {})
        if author_obj and author_obj.get("display_name"):
            authors.append(author_obj.get("display_name"))
    author_str = ", ".join(authors[:3]) + (" 等" if len(authors) > 3 else "")
    
    venue = ""
    pl = p.get("primary_location") or {}
    if pl.get("source"):
        venue = pl.get("source").get("display_name", "")

    return {
        "id": p.get("id"),
        "doi": p.get("doi"),
        "title": p.get("title"),
        "year": p.get("publication_year"),
        "citations": p.get("cited_by_count", 0),
        "venue": venue,
        "authors": author_str,
        "abstract": p.get("abstract", "").strip(),
        "url": p.get("doi") or p.get("id")
    }

categories = {
    "security": [],
    "economic": [],
    "societal": [],
    "environmental": [],
    "tourism": []
}

for raw in papers:
    p = format_paper(raw)
    t = (p["title"] or "").lower()
    ab = (p["abstract"] or "").lower()
    full = t + " " + ab

    # Skip obvious false positives (e.g. Bering Strait, Torres Strait, COVID in US without Taiwan focus)
    if "bering strait" in full or "torres strait" in full:
        continue
    if "strait of hormuz" in full and "taiwan" not in full:
        continue
    
    # Categorization rules
    if any(k in full for k in ["服貿", "economic exchanges", "trade", "investment", "e-commerce", "geopolitical risk", "supply chain", "m&a", "unusual income", "offshore premium", "taiwanese firms"]):
        if any(r in full for r in ["risk", "threat", "風險", "認知", "感知"]):
            categories["economic"].append(p)
    elif any(k in full for k in ["threat perception", "defense willingness", "invasion", "military", "self-defense", "war over the taiwan strait", "conflict prevention", "security risk", "missile", "威脅知覺", "威脅認知"]):
        categories["security"].append(p)
    elif any(k in full for k in ["cross-strait driftage", "pollution", "nuclear", "disaster", "coastal area of taiwan"]):
        categories["environmental"].append(p)
    elif any(k in full for k in ["tourist", "tourism", "passenger", "cosco star", "travel", "旅遊"]):
        categories["tourism"].append(p)
    elif any(k in full for k in ["education", "self-censorship", "ideological differences", "cross-strait relations", "cultural", "media", "covid-19"]):
        categories["societal"].append(p)

for cat, lst in categories.items():
    # Deduplicate and sort by citations, then year
    seen = set()
    dedup = []
    for item in lst:
        if item["id"] not in seen:
            seen.add(item["id"])
            dedup.append(item)
    dedup.sort(key=lambda x: (x["citations"], x["year"] or 0), reverse=True)
    categories[cat] = dedup

print("Category counts:")
for cat, lst in categories.items():
    print(f"  {cat}: {len(lst)}")

with open("categorized_papers.json", "w", encoding="utf-8") as f:
    json.dump(categories, f, ensure_ascii=False, indent=2)

print("Saved categorized_papers.json")
