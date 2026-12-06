import csv
import os
import time
from datetime import datetime

from rooms import play_room_1, play_room_2, play_room_3, play_room_4

PENALTY_SECONDS = 10
CLUE_FILE = "clues.txt"
LEADERBOARD_FILE = "leaderboard.csv"


class Player:
    """Stores a player's name, accumulated penalties, and total escape time."""

    def __init__(self, name: str, penalties: int = 0, escape_time: float = 0.0):
        clean_name = name.strip()
        if not clean_name:
            raise ValueError("Player name cannot be empty.")
        self.name = clean_name
        self.penalties = int(penalties)
        self.escape_time = float(escape_time)

    def add_penalty(self, seconds: int = PENALTY_SECONDS) -> None:
        self.penalties += seconds

    def finalize_escape_time(self, elapsed_seconds: float) -> float:
        self.escape_time = round(max(0.0, elapsed_seconds) + self.penalties, 2)
        return self.escape_time

    def to_record(self, date_str: str | None = None) -> dict:
        return {
            "name": self.name,
            "penalties": self.penalties,
            "escape_time": self.escape_time,
            "date": date_str or datetime.now().strftime("%Y-%m-%d"),
        }


def load_leaderboard(filepath: str = LEADERBOARD_FILE) -> list[dict]:
    if not os.path.exists(filepath):
        return []
    entries: list[dict] = []
    try:
        with open(filepath, "r", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                try:
                    name = str(row["name"]).strip()
                    penalties = int(float(row["penalties"]))
                    escape_time = float(row["escape_time"])
                    date_val = str(row["date"]).strip()
                    if name:
                        entries.append({
                            "name": name,
                            "penalties": penalties,
                            "escape_time": escape_time,
                            "date": date_val,
                        })
                except (KeyError, TypeError, ValueError):
                    continue
    except OSError as exc:
        print(f"Warning: Could not read leaderboard '{filepath}': {exc}")
    return entries


def save_leaderboard_entry(record: dict, filepath: str = LEADERBOARD_FILE) -> None:
    entries = load_leaderboard(filepath)
    entries.append(record)
    entries.sort(key=lambda item: item["escape_time"])
    top_five = entries[:5]

    with open(filepath, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["name", "penalties", "escape_time", "date"])
        writer.writeheader()
        writer.writerows(top_five)


def view_leaderboard(filepath: str = LEADERBOARD_FILE) -> None:
    entries = load_leaderboard(filepath)
    entries.sort(key=lambda item: item["escape_time"])
    top_five = entries[:5]

    print("\n=== LOGICVAULT TOP 5 LEADERBOARD ===")
    if not top_five:
        print("No escape records yet. Be the first to escape!")
        return

    for rank, row in enumerate(top_five, start=1):
        esc_str = int(row["escape_time"]) if float(row["escape_time"]).is_integer() else row["escape_time"]
        print(f"{rank}. {row['name']} - {esc_str} s ({row['date']})")


def start_game(clue_file: str = CLUE_FILE, leaderboard_file: str = LEADERBOARD_FILE) -> None:
    while True:
        name = input("Enter your name:\n>> ").strip()
        if name:
            break
        print("Name cannot be empty. Please try again.")

    if not os.path.exists(clue_file):
        print(f"Error: Clue file '{clue_file}' was not found. Cannot start Room 4.")
        return

    player = Player(name=name)
    quit_flag = [False]
    start_ts = time.time()

    room_runners = [
        lambda: play_room_1(player.add_penalty, quit_flag),
        lambda: play_room_2(player.add_penalty, quit_flag),
        lambda: play_room_3(player.add_penalty, quit_flag),
        lambda: play_room_4(clue_file, player.add_penalty, quit_flag),
    ]

    try:
        for runner in room_runners:
            passed = runner()
            if quit_flag[0]:
                print("You quit the game. No score is saved.")
                return
            if not passed:
                return
    except (OSError, ValueError) as exc:
        print(f"Error during puzzle: {exc}")
        return

    elapsed = time.time() - start_ts
    total_escape = player.finalize_escape_time(elapsed)

    elapsed_disp = int(round(elapsed))
    escape_disp = int(total_escape) if total_escape.is_integer() else total_escape

    print("\nYou escaped!")
    print(f"Time: {elapsed_disp} s Penalty: {player.penalties} s Escape time: {escape_disp} s")

    try:
        save_leaderboard_entry(player.to_record(), leaderboard_file)
    except OSError as exc:
        print(f"Warning: Could not save score to '{leaderboard_file}': {exc}")


def print_menu() -> None:
    print("\n= LOGICVAULT")
    print("1. Start game")
    print("2. View leaderboard")
    print("3. Exit")


def main() -> None:
    while True:
        print_menu()
        choice = input(">>").strip()
        if choice == "1":
            start_game()
        elif choice == "2":
            view_leaderboard()
        elif choice == "3":
            print("Exiting LogicVault. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1, 2, or 3.")


if __name__ == "__main__":
    main()
