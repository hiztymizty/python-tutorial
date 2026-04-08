# Level 3 Capstone Project: Number Guessing Game

## Overview

Congratulations on completing all ten lessons and ten challenges in Level 3! Now it is time to put everything together into a fun, interactive game.

You will build a **Number Guessing Game** where the computer picks a random number and the player tries to guess it. This project uses every control flow concept you learned:

- Comparison operators (`==`, `<`, `>`)
- `if`/`elif`/`else` for decision making
- Logical operators (`and`, `or`)
- `while` loops for the game loop
- `break` to end the loop when the player wins
- `for` loops and `range()` (for the play-again feature)
- Nested conditions
- `match`/`case` (for the play-again menu)
- f-strings for formatted output

---

## Requirements

Your program (`main.py`) must include:

1. **Generate a random number** between 1 and 100 (using `import random`)
2. **Ask the player to guess** the number
3. **Give hints** after each guess:
   - "Too high!" if the guess is above the secret number
   - "Too low!" if the guess is below the secret number
   - "Correct!" if they got it
4. **Track the number of attempts** and display it when they win
5. **Handle invalid input** -- if the player types something that is not a number, print a friendly error and let them try again
6. **Offer to play again** when the game ends
7. **Display a performance message** based on how many attempts it took:
   - 1 attempt: "Unbelievable! You got it first try!"
   - 2-5 attempts: "Excellent! You're a great guesser!"
   - 6-10 attempts: "Good job! Not bad at all."
   - More than 10: "You got it! Practice makes perfect."

---

## How to Complete This Project

1. Open `main.py` in this folder
2. Read the starter code and comments
3. Fill in the game logic where indicated
4. Run the program and play the game!
5. Test edge cases: guess 1, guess 100, type "abc", divide the range in half each time

---

## Example Output

```
==========================================
       NUMBER GUESSING GAME
==========================================
I'm thinking of a number between 1 and 100.
Can you guess what it is?

Attempt 1 - Enter your guess: 50
Too high! Try a lower number.

Attempt 2 - Enter your guess: 25
Too low! Try a higher number.

Attempt 3 - Enter your guess: 37
Too low! Try a higher number.

Attempt 4 - Enter your guess: 43
Too high! Try a lower number.

Attempt 5 - Enter your guess: 40
Correct! The number was 40!

You got it in 5 attempts!
Excellent! You're a great guesser!

==========================================
Would you like to play again?
  1. Yes, play again!
  2. No, I'm done.
Your choice: 2

Thanks for playing! Goodbye!
==========================================
```

---

## Stretch Goals (Optional)

- Add difficulty levels (Easy: 1-50, Medium: 1-100, Hard: 1-500)
- Keep a high score (fewest attempts across multiple games)
- Add a hint system: "The number is even/odd" after 5 wrong guesses
- Show a visual progress bar of how close the guess is

---

## Helpful Hints

- To generate a random number: `import random` then `random.randint(1, 100)`
- To check if a string is a number: `guess_text.isdigit()`
- Use a `while True` loop for the main game loop with `break` to exit
- Use another `while True` loop (or a boolean variable) for the play-again feature

---

Good luck, and have fun building your first game!
