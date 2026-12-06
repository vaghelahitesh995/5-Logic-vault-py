import csv
import os
from datetime import datetime

PENALTY_SECONDS = 10
LEADERBOARD_FILE = "leaderboard.csv"


class Player:
    def __init__(self, name: str, penalties: int = 0, escape_time: float = 0.0):
        self.name = name.strip()
        self.penalties = int(penalties)
        self.escape_time = float(escape_time)

    def add_penalty(self, seconds: int = PENALTY_SECONDS) -> None:
        self.penalties += seconds

    def finalize_escape_time(self, elapsed: float) -> float:
        self.escape_time = round(max(0.0, elapsed) + self.penalties, 2)
        return self.escape_time

    def to_record(self) -> dict:
        return {
            "name": self.name,
            "penalties": self.penalties,
            "escape_time": self.escape_time,
            "date": datetime.now().strftime("%Y-%m-%d"),
        }


def load_leaderboard(filepath: str = LEADERBOARD_FILE) -> list[dict]:
    if not os.path.exists(filepath):
        return []
    try:
        with open(filepath, "r", newline="", encoding="utf-8") as f:
            rows = []
            for r in csv.DictReader(f):
                try:
                    rows.append({
                        "name": r["name"].strip(),
                        "penalties": int(float(r["penalties"])),
                        "escape_time": float(r["escape_time"]),
                        "date": r["date"].strip(),
                    })
                except (KeyError, TypeError, ValueError):
                    continue
            return rows
    except OSError:
        return []


def save_leaderboard_entry(record: dict, filepath: str = LEADERBOARD_FILE) -> None:
    entries = load_leaderboard(filepath)
    entries.append(record)
    top5 = sorted(entries, key=lambda x: x["escape_time"])[:5]
    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["name", "penalties", "escape_time", "date"])
        writer.writeheader()
        writer.writerows(top5)


def view_leaderboard(filepath: str = LEADERBOARD_FILE) -> None:
    top5 = sorted(load_leaderboard(filepath), key=lambda x: x["escape_time"])[:5]
    print("\n=== TOP 5 LEADERBOARD ===")
    if not top5:
        print("No scores yet.")
        return
    for i, r in enumerate(top5, 1):
        print(f"{i}. {r['name']} - {r['escape_time']} s ({r['date']})")
