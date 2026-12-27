import random
import time

DIFFICULTIES = {
    "1": ("Easy", 10),
    "2": ("Medium", 5),
    "3": ("Hard", 3),
}


def choose_difficulty() -> tuple[str, int]:
    print("\nPlease select the difficulty level:")
    for key, (name, chances) in DIFFICULTIES.items():
        print(f"{key}. {name} ({chances} chances)")

    while True:
        choice = input("Enter your choice: ").strip()
        if choice in DIFFICULTIES:
            name, chances = DIFFICULTIES[choice]
            print(f"Great! You have selected the {name} difficulty level.")
            return name, chances
        print("Invalid choice. Please enter 1, 2, or 3.")


def get_hint(secret: int, hint_number: int) -> str:
    if hint_number == 1:
        parity = "even" if secret % 2 == 0 else "odd"
        return f"Hint: The number is {parity}."
    low = max(1, ((secret - 1) // 10) * 10 + 1)
    high = min(100, low + 9)
    return f"Hint: The number is between {low} and {high}."


def play_round(best_scores: dict[str, int]) -> None:
    difficulty, max_chances = choose_difficulty()
    secret = random.randint(1, 100)
    attempts = 0
    hints_used = 0

    print(f"You have {max_chances} chances to guess the correct number.")
    print("Type 'hint' anytime for a clue (up to 2 per round, does not use a chance).")
    print("Let's start the game!\n")

    start_time = time.perf_counter()

    while attempts < max_chances:
        raw = input("Enter your guess: ").strip().lower()

        if raw == "hint":
            if hints_used < 2:
                hints_used += 1
                print(get_hint(secret, hints_used))
            else:
                print("You have already used both hints for this round.")
            continue

        if not raw.isdigit():
            print("Please enter a whole number between 1 and 100 (or 'hint').")
            continue

        guess = int(raw)
        if not 1 <= guess <= 100:
            print("Out of range! Enter a number between 1 and 100.")
            continue

        attempts += 1

        if guess == secret:
            elapsed = time.perf_counter() - start_time
            word = "attempt" if attempts == 1 else "attempts"
            print(
                f"Congratulations! You guessed the correct number in "
                f"{attempts} {word} ({elapsed:.1f}s)."
            )
            if difficulty not in best_scores or attempts < best_scores[difficulty]:
                best_scores[difficulty] = attempts
                print(f"New best score for {difficulty}: {attempts} {word}!")
            return

        direction = "greater" if secret > guess else "less"
        remaining = max_chances - attempts
        print(f"Incorrect! The number is {direction} than {guess}. ({remaining} left)")

    elapsed = time.perf_counter() - start_time
    print(f"\nOut of chances! The number was {secret} ({elapsed:.1f}s).")


def main() -> None:
    print("Welcome to the Number Guessing Game!")
    print("I'm thinking of a number between 1 and 100.")

    best_scores: dict[str, int] = {}

    while True:
        play_round(best_scores)
        again = input("\nDo you want to play again? (y/n): ").strip().lower()
        if again not in {"y", "yes"}:
            if best_scores:
                print("\nBest scores this session:")
                for level, score in best_scores.items():
                    word = "attempt" if score == 1 else "attempts"
                    print(f"- {level}: {score} {word}")
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()
