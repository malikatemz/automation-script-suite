"""
scheduler.py — Run shell commands on a cron-like schedule using the `schedule` library.
Usage: python scheduler.py --config schedule.yaml
schedule.yaml format:
  jobs:
    - name: backup
      command: "cp -r ~/docs ~/backup"
      every: "1 hour"
    - name: health check
      command: "curl -s https://example.com/health"
      every: "5 minutes"
    - name: nightly report
      command: "python reports.py"
      at: "09:00"
      days: ["monday", "tuesday", "wednesday", "thursday", "friday"]
"""
import argparse
import subprocess
import time
from datetime import datetime

import schedule
import yaml

# Singular/plural unit name → schedule library unit property
UNIT_METHODS = {
    "second": "seconds",
    "seconds": "seconds",
    "minute": "minutes",
    "minutes": "minutes",
    "hour": "hours",
    "hours": "hours",
    "day": "days",
    "days": "days",
    "week": "weeks",
    "weeks": "weeks",
}


def run_job(job: dict):
    name = job.get("name", "unnamed")
    cmd = job["command"]
    print(f"[{datetime.now():%Y-%m-%d %H:%M:%S}] Running job: {name}")
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if result.returncode == 0:
        print(f"  ✓ {name} completed")
    else:
        print(f"  ✗ {name} failed: {result.stderr.strip()}")


def load_jobs(config_path: str) -> list[dict]:
    with open(config_path) as f:
        config = yaml.safe_load(f)
    return config.get("jobs", [])


def register_jobs(jobs: list[dict]):
    for job in jobs:
        every = job.get("every")
        at = job.get("at")
        days = job.get("days", [])

        def make_task(j):
            return lambda: run_job(j)

        if every:
            parts = every.split()
            value = int(parts[0])
            unit = UNIT_METHODS.get(parts[-1].rstrip("s"), parts[-1].rstrip("s"))
            getattr(schedule.every(value), unit).do(make_task(job))
        elif at:
            day_schedule = schedule.every()
            if days:
                for day in days:
                    getattr(day_schedule, day).at(at).do(make_task(job))
            else:
                day_schedule.day.at(at).do(make_task(job))


def run_scheduler(config_path: str):
    jobs = load_jobs(config_path)
    print(f"Scheduler started with {len(jobs)} job(s).")
    register_jobs(jobs)

    while True:
        schedule.run_pending()
        interval = schedule.idle_seconds()
        if interval is not None and interval > 0:
            time.sleep(interval)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Run jobs on a cron-like schedule")
    parser.add_argument("--config", default="schedule.yaml", help="Path to schedule config YAML")
    args = parser.parse_args()
    run_scheduler(args.config)
