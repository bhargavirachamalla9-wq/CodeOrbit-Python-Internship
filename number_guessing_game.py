# Task 3: Number Guessing Game
# The computer chooses a random number. Try to guess it!

import random


def play_round():
    """Run one round of the number guessing game."""
    secret_number = random.randint(1, 100)
    attempts = 0
    print("\nI have chosen a number between 1 and 100.")
    while True:
        try:
            guess = int(input("Enter your guess: "))
        except ValueError:
            print("Please enter a valid whole number.")
            continue
        if not 1 <= guess <= 100:
            print("Your guess must be between 1 and 100.")
            continue
        attempts += 1
        if guess < secret_number:
            print("Too low! Try a higher number.")
        elif guess > secret_number:
            print("Too high! Try a lower number.")
        else:
            print(f"Correct! You guessed it in {attempts} attempts.")
            return attempts


def main():
    """Allow the user to play multiple rounds."""
    total_rounds = 0
    total_attempts = 0
    print("===== NUMBER GUESSING GAME =====")
    while True:
        attempts = play_round()
        total_rounds += 1
        total_attempts += attempts
        again = input("\nWould you like to play another round? (yes/no): ")
        if again.strip().lower() not in ("yes", "y"):
            break
    print("\n===== GAME SUMMARY =====")
    print(f"Rounds played: {total_rounds}")
    print(f"Total valid guesses: {total_attempts}")
    if total_rounds:
        print(f"Average guesses per round: {total_attempts / total_rounds:.1f}")
    print("Thanks for playing!")


if __name__ == "__main__":
    main()
