# ⚡ Automation Script Suite

Three production-ready automation scripts for everyday workflows.

## Tools

| Script | What it does |
|--------|-------------|
| `organiser.py` | Sorts files in a directory into subfolders by type |
| `scraper.py` | Scrapes headlines + links from any webpage |
| `scheduler.py` | Runs shell commands on a configurable interval schedule |

## Setup
```bash
pip install -r requirements.txt
```

## Usage

```bash
# Organise Downloads folder (dry run first)
python organiser.py --dir ~/Downloads --dry-run
python organiser.py --dir ~/Downloads

# Scrape Hacker News titles
python scraper.py --url https://news.ycombinator.com --tag a --class titleline

# Run scheduled jobs from config
python scheduler.py --config schedule.yaml
```

## Stack
Python 3.11+ · requests · BeautifulSoup4 · PyYAML

## Part of
[Cybersecurity + Automation + AI 5-Month Roadmap](https://github.com/malikatemz) — Month 1
