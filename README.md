# 5-Logic-vault-py LogicVault — A Text-Based Challenge System Using Python

A timed, text-based Python puzzle game where you are locked inside **LogicVault** and must solve four randomized logic rooms in order to escape and earn a spot on the Top 5 fastest leaderboard.

## The Four Rooms

| Room | Challenge | Core Concepts |
| :--- | :--- | :--- |
| **1. Prime Door** | Enter the next prime number after a randomly chosen integer. | Loops, conditions |
| **2. Fibonacci Lock** | Enter the next number in a randomized Fibonacci sequence. | Loops / recursion, modules |
| **3. Triangle Gate** | Choose the option (`A`, `B`, or `C`) whose side lengths form a right-angled triangle ($a^2 + b^2 = c^2$). | Tuples, lists, conditions |
| **4. Secret File** | Identify the single word that appears **exactly three times** in the clue text file. | File handling, strings, dictionaries |

## Game Rules

1. Enter your player name to start the escape timer.
2. Solve Rooms 1 through 4 in sequence; a door opens only on a correct answer.
3. Every wrong or invalid answer adds a **10-second penalty**.
4. Type `quit` at any prompt to exit immediately without saving a score.
5. **Escape Time** = Actual Time Taken + Total Penalties.
6. The leaderboard displays the **Top 5 fastest players** along with their completion dates.

## Project Structure

```text
logicvault/
├── rooms.py            # User-defined module containing the 4 room puzzle functions
├── main.py             # Main menu, timer, Player class, and leaderboard handling
├── clues.txt           # Text file containing word clues for Room 4
├── leaderboard.json    # Saved Top 5 fastest escape records with dates
└── README.md           # Project documentation
```

## Requirements & Setup

* **Python Version:** Python 3.8 or higher
* **Libraries Used:** Built-in Python standard library modules (`random`, `time`, `datetime`, `json`, `os`) — no external `pip` installation required.

### How to Run

1. Ensure `rooms.py`, `main.py`, and `clues.txt` are in the same directory.
2. Start the game:

```bash
python main.py
```

## Sample Gameplay

```text
==== LOGICVAULT =====
1. Start game
2. View leaderboard
3. Exit
>> 1
Enter your name:
>> Asha
ROOM 1: Enter the next prime number after 23.
>> 27
Wrong. 10-second penalty.
>> 29
Door opened!
ROOM 2: 1, 1, 2, 3, 5, 8, ?
>> 13
Door opened!
ROOM 3: Which is a right-angled triangle?
A. (2, 3, 4)  B. (6, 8, 10)  C. (5, 5, 5)
>> B
Door opened!
ROOM 4: The file contains: key door key lamp door key
Which word appears exactly three times?
>> key
You escaped!
Time: 95 s  Penalty: 10 s  Escape time: 105 s
```

## Technical Highlights

* **OOP & Modularity:** Uses a `Player` class (`name`, `penalties`, `escape_time`) in `main.py` and separates room puzzle logic into `rooms.py`.
* **Dynamic Puzzles:** Randomizes prime starting points, Fibonacci slices, triangle options (guaranteeing exactly one right-angled triangle), and clue word orders (guaranteeing exactly one word appears three times).
* **Error Handling:** Gracefully handles non-numeric inputs, invalid option letters, and missing clue or leaderboard files without crashing the game.
