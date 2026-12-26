
import random
import string
from collections import Counter


# ==========================================
# CODEQUEST - INTERACTIVE PYTHON TOOLKIT
# ==========================================

MIN_NUMBER = 1
MAX_NUMBER = 100

LEVELS = {
    "1": ("Beginner", 10),
    "2": ("Intermediate", 7),
    "3": ("Advanced", 5)
}


# ==========================================
# NUMBER CHALLENGE
# ==========================================

def select_level():
    print("\nChoose your challenge level:")
    for key, value in LEVELS.items():
        print(f"{key}. {value[0]} - {value[1]} chances")

    while True:
        choice = input("Your choice: ").strip()

        if choice in LEVELS:
            return LEVELS[choice]

        print("Please select a valid level.")


def get_number():
    while True:
        try:
            value = int(input("Your guess: "))

            if MIN_NUMBER <= value <= MAX_NUMBER:
                return value

            print("Number must be between 1 and 100.")

        except ValueError:
            print("Invalid entry. Enter a whole number.")


def provide_clue(number, target):
    gap = abs(number - target)

    if number < target:
        message = "The hidden number is higher."
    else:
        message = "The hidden number is lower."

    if gap <= 5:
        print(message, "You are extremely close!")
    elif gap <= 15:
        print(message, "You are getting warmer.")
    else:
        print(message, "Try another range.")


def number_challenge(record):
    level, chances = select_level()

    target = random.randint(MIN_NUMBER, MAX_NUMBER)
    attempts = 0
    success = False

    print(f"\nChallenge started: {level}")
    print("Find the number from 1 to 100.")

    while attempts < chances:
        print(f"\nChance {attempts + 1}/{chances}")

        answer = get_number()
        attempts += 1

        if answer == target:
            success = True
            break

        provide_clue(answer, target)

    print("\n========== CHALLENGE RESULT ==========")

    if success:
        points = max(10, 100 - (attempts - 1) * 10)
        record["wins"] += 1

        print("Status: SUCCESS!")
        print("Correct number:", target)
        print("Attempts used:", attempts)
        print("Points earned:", points)

        if points > record["high_score"]:
            record["high_score"] = points
            print("Congratulations! New highest score.")

    else:
        points = 0
        record["losses"] += 1

        print("Status: CHALLENGE FAILED")
        print("Correct number:", target)
        print("Points earned: 0")

    record["played"] += 1
    record["attempts"] += attempts


# ==========================================
# PLAYER RECORD
# ==========================================

def show_record(record):
    print("\n========== PLAYER RECORD ==========")

    print("Total challenges:", record["played"])
    print("Successful games:", record["wins"])
    print("Unsuccessful games:", record["losses"])
    print("Highest score:", record["high_score"])
    print("Total guesses:", record["attempts"])

    if record["played"]:
        percentage = record["wins"] / record["played"] * 100
        print(f"Success rate: {percentage:.2f}%")
    else:
        print("No challenge completed yet.")


# ==========================================
# TEXT INSPECTOR
# ==========================================

def read_document():
    path = input(
        "\nEnter text filename (Enter for sample.txt): "
    ).strip()

    if not path:
        path = "sample.txt"

    try:
        with open(path, "r", encoding="utf-8") as document:
            return document.read(), path

    except FileNotFoundError:
        print("Document not found. Check its name and location.")

    except OSError as problem:
        print("File could not be accessed:", problem)

    return None, None


def extract_words(text):
    text = text.lower()

    # Remove punctuation without changing the original file.
    text = text.translate(
        str.maketrans("", "", string.punctuation)
    )

    return text.split()


def inspect_document():
    content, filename = read_document()

    if content is None:
        return

    words = extract_words(content)

    if len(words) == 0:
        print("This document does not contain any words.")
        return

    counts = Counter(words)

    print("\n" + "=" * 42)
    print("             TEXT INSPECTOR")
    print("=" * 42)

    print("Document:", filename)
    print("Total words:", len(words))
    print("Unique words:", len(counts))
    print("Longest word:", max(words, key=len))
    print("Shortest word:", min(words, key=len))

    print("\nMOST USED WORDS")
    print("-" * 32)
    print(f"{'WORD':<22}{'COUNT':>8}")

    for word, total in counts.most_common(10):
        print(f"{word:<22}{total:>8}")

    print("-" * 32)

    keyword = input(
        "\nEnter a word to search (Enter to skip): "
    ).strip().lower()

    if keyword:
        print(
            f"'{keyword}' occurs "
            f"{counts.get(keyword, 0)} time(s)."
        )

    print("\nDocument inspection finished.")


# ==========================================
# APPLICATION MENU
# ==========================================

def print_menu():
    print("\n")
    print("=" * 44)
    print("             CODEQUEST")
    print("        INTERACTIVE PYTHON TOOLKIT")
    print("=" * 44)

    print("1. Start Number Challenge")
    print("2. Inspect a Text Document")
    print("3. View Player Record")
    print("4. Close Application")

    print("=" * 44)


def main():
    record = {
        "played": 0,
        "wins": 0,
        "losses": 0,
        "high_score": 0,
        "attempts": 0
    }

    print("\nWelcome to CodeQuest!")
    print("Choose a tool and start exploring.")

    while True:
        print_menu()

        option = input("Select an option: ").strip()

        if option == "1":
            number_challenge(record)

        elif option == "2":
            inspect_document()

        elif option == "3":
            show_record(record)

        elif option == "4":
            print("\nApplication closed successfully.")
            print("Thank you for exploring CodeQuest!")
            break

        else:
            print("Invalid option. Please try again.")


if __name__ == "__main__":
    main()
