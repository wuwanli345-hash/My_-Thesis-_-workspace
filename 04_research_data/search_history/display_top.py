import json

with open("filtered_relevant_papers.json", "r", encoding="utf-8") as f:
    papers = json.load(f)

print(f"Total in filtered: {len(papers)}")
top_list = []
for i, p in enumerate(papers):
    title = (p["title"] or "").lower()
    abstract = (p["abstract"] or "").lower()
    score = 0
    if any(k in title for k in ['cross-strait', 'taiwan', 'strait', '兩岸', '台海', '台灣']):
        score += 2
    if any(k in title for k in ['risk', 'threat', '風險', '威脅', 'crisis', 'tension', 'security']):
        score += 2
    if any(k in title for k in ['perception', 'perceptions', 'perceived', '知覺', '感知', '認知']):
        score += 2
    if score >= 4:
        top_list.append((score, p))

top_list.sort(key=lambda x: (x[0], x[1]["citations"], x[1]["year"] or 0), reverse=True)

for idx, (s, p) in enumerate(top_list[:22], 1):
    print(f"[{idx}] (Score {s} | {p['year']} | Cites: {p['citations']}) {p['title']}")
    print(f"     Authors: {p['authors']}")
    print(f"     Venue: {p['venue']}")
    print(f"     URL/DOI: {p['doi'] or p['id']}")
    print(f"     Abstract: {p['abstract'][:220]}...")
    print()
