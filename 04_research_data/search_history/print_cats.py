import json

with open('categorized_papers.json', 'r', encoding='utf-8') as f:
    cats = json.load(f)

for cat_name in ['security', 'economic']:
    papers = cats[cat_name]
    print(f"=== Category: {cat_name} (Total: {len(papers)}) ===")
    for p in papers[:8]:
        print(f"* [{p['year']}] {p['title']}")
        print(f"  Authors: {p['authors']} | Venue: {p['venue']} | Cites: {p['citations']}")
        print(f"  URL: {p['url']}")
        print(f"  Abstract: {p['abstract'][:200]}...")
        print()
