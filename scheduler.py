"""
scheduler.py — Run shell commands on a cron-like schedule.
Usage: python scheduler.py --config schedule.yaml
schedule.yaml format:
  jobs:
    - name: backup
      command: "cp -r ~/docs ~/backup"
      interval_minutes: 60
"""
import argparse
import subprocess
import time
import yaml
from datetime import datetime

def run_job(job: dict):
    name = job.get("name", "unnamed")
    cmd = job["command"]
    print(f"[{datetime.now():%H:%M:%S}] Running job: {name}")
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if result.returncode == 0:
        print(f"  ✓ {name} completed")
    else:
        print(f"  ✗ {name} failed: {result.stderr.strip()}")

def schedule(config_path: str):
    with open(config_path) as f:
        config = yaml.safe_load(f)
    jobs = config.get("jobs", [])
    trackers = {job["name"]: 0 for job in jobs}
    print(f"Scheduler started with {len(jobs)} jobs.")
    while True:
        now = time.time()
        for job in jobs:
            interval = job.get("interval_minutes", 60) * 60
            last = trackers[job["name"]]
            if now - last >= interval:
                run_job(job)
                trackers[job["name"]] = now
        time.sleep(30)

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", default="schedule.yaml")
    args = parser.parse_args()
    schedule(args.config)
