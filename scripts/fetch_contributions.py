#!/usr/bin/env python3
import json, re
from datetime import datetime
from pathlib import Path
import requests
from bs4 import BeautifulSoup

USERNAME = "mRoMeNxD"
URL = f"https://github.com/users/{USERNAME}/contributions"
OUT = Path("data/contributions.json")

def main():
    r = requests.get(URL, timeout=20, headers={"User-Agent": "mRoMeNxD-profile/1.0"})
    r.raise_for_status()
    soup = BeautifulSoup(r.text, "html.parser")
    days = []
    for cell in soup.select("td.ContributionCalendar-day[data-date]"):
        date = cell.get("data-date")
        level = cell.get("data-level", "0")
        if date:
            days.append({"date": date, "level": int(level) if level.isdigit() else 0})
    if not days:
        # Fallback selector for GitHub markup changes.
        for cell in soup.select("[data-date][data-level]"):
            date = cell.get("data-date")
            level = cell.get("data-level", "0")
            if date:
                days.append({"date": date, "level": int(level) if level.isdigit() else 0})
    days = sorted({d["date"]: d for d in days}.values(), key=lambda x: x["date"])
    if not days:
        raise RuntimeError("No contribution cells found. GitHub may have changed its HTML.")
    totals = {}
    for d in days:
        month = d["date"][:7]
        totals[month] = totals.get(month, 0) + (0 if d["level"] == 0 else 1)
    total_days_with_activity = sum(1 for d in days if d["level"] > 0)
    best_day = max(days, key=lambda d: d["level"])
    payload = {
        "username": USERNAME,
        "fetched_at": datetime.utcnow().isoformat() + "Z",
        "days": days,
        "summary": {
            "active_days": total_days_with_activity,
            "best_level": best_day["level"],
            "best_day": best_day["date"],
            "months": totals,
        },
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"Wrote {len(days)} days to {OUT}")

if __name__ == "__main__":
    main()
