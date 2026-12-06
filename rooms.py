import random
import re
from collections import Counter


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


def next_prime(n: int) -> int:
    candidate = n + 1
    while not is_prime(candidate):
        candidate += 1
    return candidate


def fibonacci_up_to(length: int = 7) -> list[int]:
    seq = [1, 1]
    while len(seq) < length:
        seq.append(seq[-1] + seq[-2])
    return seq


def is_right_angled(sides: tuple[int, int, int]) -> bool:
    a, b, c = sorted(sides)
    return a * a + b * b == c * c


def find_word_appearing_thrice(filepath: str) -> tuple[str, str]:
    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    words = re.findall(r"[A-Za-z0-9_]+", text.lower())
    counts = Counter(words)
    matches = [word for word, cnt in counts.items() if cnt == 3]
    if len(matches) != 1:
        raise ValueError(
            f"Expected exactly one word appearing 3 times in '{filepath}', found {matches} (counts: {dict(counts)})."
        )
    return text.strip(), matches[0]


def play_room_1(on_wrong, quit_flag: list[bool]) -> bool:
    base_num = random.randint(10, 60)
    target = next_prime(base_num)
    while True:
        raw = input(f"ROOM 1: Enter the next prime number after {base_num}.\n>> ").strip()
        if raw.lower() == "quit":
            quit_flag[0] = True
            return False
        try:
            guess = int(raw)
        except ValueError:
            print("Invalid input. Enter an integer or 'quit'.")
            on_wrong()
            continue

        if guess == target:
            print("Door opened!")
            return True
        print("Wrong. 10-second penalty.")
        on_wrong()


def play_room_2(on_wrong, quit_flag: list[bool]) -> bool:
    start_offset = random.randint(0, 3)
    full_fib = fibonacci_up_to(12)
    shown = full_fib[start_offset : start_offset + 6]
    answer = full_fib[start_offset + 6]
    prompt_seq = ", ".join(str(x) for x in shown) + ", ?"

    while True:
        raw = input(f"ROOM 2: {prompt_seq}\n>> ").strip()
        if raw.lower() == "quit":
            quit_flag[0] = True
            return False
        try:
            guess = int(raw)
        except ValueError:
            print("Invalid input. Enter a number or 'quit'.")
            on_wrong()
            continue

        if guess == answer:
            print("Door opened!")
            return True
        print("Wrong. 10-second penalty.")
        on_wrong()


def play_room_3(on_wrong, quit_flag: list[bool]) -> bool:
    right_options = [
        (3, 4, 5),
        (5, 12, 13),
        (6, 8, 10),
        (8, 15, 17),
        (9, 12, 15),
    ]
    non_right_pool = [
        (2, 3, 4),
        (5, 5, 5),
        (4, 6, 7),
        (7, 8, 10),
        (3, 5, 7),
        (6, 7, 9),
    ]

    correct_triple = random.choice(right_options)
    distractors = random.sample(non_right_pool, 2)
    choices = [correct_triple, distractors[0], distractors[1]]
    random.shuffle(choices)

    labels = ["A", "B", "C"]
    correct_label = labels[choices.index(correct_triple)]

    while True:
        print("ROOM 3: Which is a right-angled triangle?")
        print(f"A. {choices[0]}  B. {choices[1]}  C. {choices[2]}")
        raw = input(">> ").strip().upper()
        if raw == "QUIT":
            quit_flag[0] = True
            return False
        if raw in labels and raw == correct_label:
            print("Door opened!")
            return True
        if raw not in labels:
            print("Invalid choice. Pick A, B, or C (or type 'quit').")
        else:
            print("Wrong. 10-second penalty.")
        on_wrong()


def play_room_4(clue_file: str, on_wrong, quit_flag: list[bool]) -> bool:
    clue_text, target_word = find_word_appearing_thrice(clue_file)
    while True:
        print(f"ROOM 4: The file contains: {clue_text}")
        raw = input("Which word appears exactly three times?\n>> ").strip().lower()
        if raw == "quit":
            quit_flag[0] = True
            return False
        if raw == target_word:
            print("Door opened!")
            return True
        print("Wrong. 10-second penalty.")
        on_wrong()
