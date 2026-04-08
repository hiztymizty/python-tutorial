# ============================================
# Level 3 Capstone: Number Guessing Game
# ============================================
# The computer picks a random number between 1 and 100.
# The player tries to guess it with hints ("too high"
# or "too low") after each guess.
#
# Concepts used:
#   - Comparison operators (==, <, >)
#   - if/elif/else
#   - Logical operators (and, or)
#   - while loops (game loop + play again loop)
#   - break (to exit when the player wins)
#   - for loop and range() (not strictly needed, but
#     used for the performance message)
#   - match/case (for the play-again menu)
#   - f-strings for formatted output
#
# How to play:
#   Just run this file! python main.py
# ============================================

# We need the 'random' module to pick a random number.
# Modules are like toolboxes -- 'random' has tools for
# generating random numbers. We'll learn more in Level 5!
import random


# --- WELCOME MESSAGE ---
print("=" * 45)
print("        NUMBER GUESSING GAME")
print("=" * 45)

# This controls whether we keep playing rounds
playing = True

# Track the best score across all games
best_score = None  # None means "no score yet"

while playing:
    # --- SETUP A NEW GAME ---
    # Pick a random number between 1 and 100 (inclusive)
    secret_number = random.randint(1, 100)

    # How many guesses the player has made this round
    attempts = 0

    # Has the player guessed correctly?
    guessed_correctly = False

    print()
    print("I'm thinking of a number between 1 and 100.")
    print("Can you guess what it is?")
    print()

    # --- MAIN GAME LOOP ---
    # Keep asking for guesses until the player gets it right
    while not guessed_correctly:
        attempts += 1

        # Get the player's guess
        guess_text = input(f"Attempt {attempts} - Enter your guess: ")

        # --- INPUT VALIDATION ---
        # Check if they typed a valid number
        # isdigit() returns True only if every character is 0-9
        # (It does not handle negative numbers, but our range is 1-100)
        if not guess_text.isdigit():
            print("  That's not a valid number! Please enter a number between 1 and 100.")
            # Undo the attempt count since this wasn't a real guess
            attempts -= 1
            print()
            continue  # Skip back to the top of the loop

        # Convert the string to an integer
        guess = int(guess_text)

        # --- RANGE CHECK ---
        # Make sure the guess is between 1 and 100
        if guess < 1 or guess > 100:
            print("  Please guess a number between 1 and 100!")
            attempts -= 1
            print()
            continue

        # --- COMPARE THE GUESS TO THE SECRET NUMBER ---
        if guess > secret_number:
            print("  Too high! Try a lower number.")
        elif guess < secret_number:
            print("  Too low! Try a higher number.")
        else:
            # guess == secret_number -- they got it!
            guessed_correctly = True
            print(f"  Correct! The number was {secret_number}!")

        print()

    # --- GAME OVER: SHOW RESULTS ---
    print(f"You got it in {attempts} attempt{'s' if attempts != 1 else ''}!")

    # Performance message based on number of attempts
    if attempts == 1:
        print("Unbelievable! You got it on the first try!")
    elif attempts <= 5:
        print("Excellent! You're a great guesser!")
    elif attempts <= 10:
        print("Good job! Not bad at all.")
    else:
        print("You got it! Practice makes perfect.")

    # Update best score
    if best_score is None or attempts < best_score:
        best_score = attempts
        if best_score == attempts and attempts > 0:
            print(f"New best score: {best_score} attempt{'s' if best_score != 1 else ''}!")

    # --- PLAY AGAIN MENU ---
    print()
    print("=" * 45)
    print("Would you like to play again?")
    print("  1. Yes, play again!")
    print("  2. No, I'm done.")
    choice = input("Your choice: ")

    # Use match/case for the menu (Python 3.10+)
    match choice:
        case "1" | "yes" | "y":
            print("\nGreat! Let's play again!")
        case "2" | "no" | "n":
            playing = False
        case _:
            print("I'll take that as a no!")
            playing = False

# --- GOODBYE MESSAGE ---
print()
if best_score is not None:
    print(f"Your best score was {best_score} attempt{'s' if best_score != 1 else ''}!")
print("Thanks for playing! Goodbye!")
print("=" * 45)
