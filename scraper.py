"""
web_scraper.py — Scrape headlines + links from any webpage.
Usage: python scraper.py --url https://news.ycombinator.com --tag a --class titleline
"""
import argparse
import requests
from bs4 import BeautifulSoup

def scrape(url: str, tag: str, class_name: str | None = None) -> list[dict]:
    resp = requests.get(url, timeout=10, headers={"User-Agent": "Mozilla/5.0"})
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")
    elements = soup.find_all(tag, class_=class_name) if class_name else soup.find_all(tag)
    results = []
    for el in elements:
        text = el.get_text(strip=True)
        href = el.get("href", "")
        if text:
            results.append({"text": text, "href": href})
    return results

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Scrape webpage elements")
    parser.add_argument("--url", required=True)
    parser.add_argument("--tag", default="a")
    parser.add_argument("--class", dest="class_name", default=None)
    args = parser.parse_args()
    for item in scrape(args.url, args.tag, args.class_name):
        print(f"{item['text'][:80]:<80} | {item['href']}")
