import json
import sys

def parse_file(filename):
    try:
        with open(filename, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except Exception:
        with open(filename, 'r', encoding='utf-16') as f:
            data = json.load(f)
    print(f"Total found in query: {data.get('meta', {}).get('count')}")
    for idx, r in enumerate(data.get('results', []), 1):
        title = r.get('title')
        year = r.get('publication_year')
        doi = r.get('doi')
        cites = r.get('cited_by_count')
        openalex_id = r.get('id')
        venue = ""
        if r.get('primary_location') and r.get('primary_location').get('source'):
            venue = r.get('primary_location').get('source').get('display_name', '')
        print(f"{idx}. [{year}] {title}")
        if venue:
            print(f"   Venue: {venue}")
        print(f"   DOI: {doi}")
        print(f"   Citations: {cites}")
        print(f"   OpenAlex ID: {openalex_id}")
        print()

if __name__ == '__main__':
    filename = sys.argv[1] if len(sys.argv) > 1 else 'search_crossstrait.json'
    parse_file(filename)
