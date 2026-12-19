
import random
import string
from collections import Counter


# PART 1: NUMBER GUESSING GAME

def number_guessing_game():

    best_score = 100

    while True:
        secret_number = random.randint(1, 100)
        attempts = 0
        max_attempts = 10
        score = 100

        print("\n===== NUMBER GUESSING GAME =====")
        print("Guess a number between 1 and 100")
        print("You have 10 attempts")

        while attempts < max_attempts:

            try:
                guess = int(input("\nEnter your guess: "))

                if guess < 1 or guess > 100:
                    print("Enter a number between 1 and 100")
                    continue

            except ValueError:
                print("Invalid input! Enter a whole number.")
                continue

            attempts += 1

            if guess == secret_number:
                print("Congratulations! Correct guess!")
                break

            elif guess > secret_number:
                print("Too High!")

            else:
                print("Too Low!")

            score -= 10

        if attempts == max_attempts and guess != secret_number:
            print("\nGame Over!")
            print("The correct number was:", secret_number)

        if guess == secret_number:
            print("\nYou won in", attempts, "attempts!")
        else:
            score = 0

        print("Your score:", score)

        if score > best_score or best_score == 100:
            best_score = score

        print("Best score:", best_score)

        choice = input("\nPlay again? (yes/no): ").lower()

        if choice != "yes":
            break


# PART 2: WORD COUNTER

def count_words():

    print("\n===== WORD COUNTER =====")

    path = input("Enter text file name (sample.txt): ")

    try:
        with open(path, "r", encoding="utf-8") as file:
            text = file.read().lower()

    except FileNotFoundError:
        print("File not found:", path)
        return

    text = text.translate(
        str.maketrans("", "", string.punctuation)
    )

    words = text.split()

    counts = Counter(words)

    print("\nTotal words:", sum(counts.values()))
    print("Unique words:", len(counts))

    print("\n===== TOP 10 WORDS =====")
    print("Word             Count")
    print("----------------------")

    for word, number in counts.most_common(10):
        print(f"{word:<15}{number:>5}")


# PART 3: MAIN MENU

def main():

    while True:

        print("\n==============================")
        print(" NUMBER GUESSING & WORD COUNTER")
        print("==============================")

        print("1. Play Number Guessing Game")
        print("2. Count Words in a File")
        print("3. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":
            number_guessing_game()

        elif choice == "2":
            count_words()

        elif choice == "3":
            print("Thank you for using the program!")
            break

        else:
            print("Invalid choice! Try again.")


# START PROGRAM

if __name__ == "__main__":
    main()
    