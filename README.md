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

# Run scheduled jobs from config (uses the `schedule` library)
python scheduler.py --config schedule.yaml

### schedule.yaml example
```yaml
jobs:
  - name: backup
    command: "cp -r ~/docs ~/backup"
    every: "1 hour"              # every N seconds/minutes/hours/days/weeks
  - name: health check
    command: "curl -s https://example.com/health"
    every: "5 minutes"
  - name: daily report
    command: "python reports.py"
    at: "09:00"                  # HH:MM — runs once per day at that time
    days: ["monday", "friday"]  # optional: restrict to specific weekdays
```

## Stack
Python 3.11+ · requests · BeautifulSoup4 · PyYAML · schedule

## Part of
[Cybersecurity + Automation + AI 5-Month Roadmap](https://github.com/malikatemz) — Month 1
