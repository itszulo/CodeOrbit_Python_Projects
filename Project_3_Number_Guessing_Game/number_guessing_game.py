# Project 3: Number Guessing Game
# CodeOrbit Tech Internship
# Developed by Zoha Shaikh

# Import the random module
import random

# Display game heading
print("==============================")
print("     NUMBER GUESSING GAME")
print("==============================")

# Display game instructions
print("\nWelcome to the Number Guessing Game!")
print("Guess a number between 1 and 100.")
print("Try to guess the correct number!")

# Repeat the game until the player chooses to exit
while True:

    # Generate a random number between 1 and 100
    secret_number = random.randint(1, 100)

    # Initialize the attempt counter
    attempts = 0

    # Allow the user to guess until the number is correct
    while True:
        try:
            guess = int(input("\nEnter your guess: "))

            if not 1 <= guess <= 100:
                print("Please enter a number between 1 and 100.")
                continue

        except ValueError:
            print("Invalid input! Please enter a whole number.")
            continue

        attempts += 1

        if guess < secret_number:
            print("Too low! Try again.")

        elif guess > secret_number:
            print("Too high! Try again.")

        else:
            print("Congratulations! You guessed the correct number!")
            print(f"Total attempts: {attempts}")
            break

    # Ask the player whether to play again
    while True:
        play_again = input("\nDo you want to play again? (yes/no): ").strip().lower()

        if play_again in ("yes", "no"):
            break

        print("Invalid choice! Please enter yes or no.")

    if play_again == "no":
        print("\nThank you for playing!")
        break

    print("\nStarting a new game...")
