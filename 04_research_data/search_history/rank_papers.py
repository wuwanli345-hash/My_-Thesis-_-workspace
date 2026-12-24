import json

with open("openalex_cross_strait_risk_papers.json", "r", encoding="utf-8") as f:
    papers = json.load(f)

print(f"Total papers: {len(papers)}")

relevant_papers = []

keywords_strong = [
    "risk perception", "perceived risk", "threat perception", "perceptions of risk",
    "risk assessment", "geopolitical risk", "security dilemma", "risk", "perception",
    "風險感知", "風險認知", "威脅認知", "知覺", "安全認知"
]

taiwan_terms = ["taiwan", "cross-strait", "taiwan strait", "taipei", "兩岸", "台海", "台灣", "臺灣"]

for p in papers:
    title = (p.get("title") or "").lower()
    abstract = (p.get("abstract") or "").lower()
    full_text = title + " " + abstract
    
    # Check if Taiwan / cross-strait related
    has_tw = any(t in full_text for t in taiwan_terms)
    # Check if risk / perception related
    has_risk = any(k in full_text for k in keywords_strong)
    
    if has_tw and has_risk:
        # Extract authors
        authors = []
        for a in p.get("authorships", []):
            author_obj = a.get("author", {})
            if author_obj and author_obj.get("display_name"):
                authors.append(author_obj.get("display_name"))
        venue = ""
        pl = p.get("primary_location") or {}
        if pl.get("source"):
            venue = pl.get("source").get("display_name", "")

        relevant_papers.append({
            "id": p.get("id"),
            "doi": p.get("doi"),
            "title": p.get("title"),
            "year": p.get("publication_year"),
            "citations": p.get("cited_by_count", 0),
            "venue": venue,
            "authors": ", ".join(authors[:3]) + (" et al." if len(authors) > 3 else ""),
            "abstract": p.get("abstract", "")[:350] + ("..." if len(p.get("abstract", "")) > 350 else ""),
            "query": p.get("query_matched")
        })

print(f"Relevant papers count: {len(relevant_papers)}")

# Sort by citations descending, then year
relevant_papers.sort(key=lambda x: (x["citations"], x["year"] or 0), reverse=True)

for i, p in enumerate(relevant_papers[:25], 1):
    print(f"[{i}] ({p['year']}) {p['title']}")
    print(f"    Authors: {p['authors']} | Venue: {p['venue']} | Cites: {p['citations']}")
    print(f"    DOI/URL: {p['doi'] or p['id']}")
    print(f"    Summary: {p['abstract'][:150]}...")
    print()

with open("filtered_relevant_papers.json", "w", encoding="utf-8") as f:
    json.dump(relevant_papers, f, ensure_ascii=False, indent=2)
