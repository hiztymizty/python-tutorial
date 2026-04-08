# Level 5 Capstone: Quiz Game Engine

## What You're Building

A **Quiz Game Engine** that tests your knowledge with multiple-choice questions!
This project puts together everything you learned in Level 5:

- **Functions** -- The game logic is organized into clean, reusable functions
- **Modules** -- Questions, scoring, and display are split into separate files
- **Imports** -- Each file imports what it needs from the others
- **Docstrings** -- Every function is documented
- **`__name__ == "__main__"`** -- Modules can be tested individually
- **Standard library** -- Uses `random` for shuffling and `datetime` for timestamps

## Project Structure

```
capstone/
    README.md           <-- You are here!
    main.py             <-- Main game loop (run this!)
    questions.py        <-- Quiz questions stored as a list of dicts
    scoring.py          <-- Functions for tracking and calculating scores
    display.py          <-- Functions for formatted output
```

## How to Run

```bash
cd level_05_functions_and_modules/capstone
python main.py
```

## How It Works

1. The game loads questions from `questions.py`
2. Questions are shuffled randomly
3. Each question is displayed with 4 choices (via `display.py`)
4. The player picks an answer (A, B, C, or D)
5. The game tracks right/wrong answers (via `scoring.py`)
6. At the end, a full score report is shown

## What You'll Practice

| Concept | Where It's Used |
|---------|----------------|
| Defining functions | Every file has functions |
| Parameters & return values | Functions pass data around |
| Default arguments | Display functions have formatting defaults |
| Docstrings | Every function is documented |
| Creating modules | questions.py, scoring.py, display.py |
| Importing modules | main.py imports from all three |
| Standard library (random) | Shuffling questions and answer order |
| Standard library (datetime) | Timestamping the quiz results |
| `__name__ == "__main__"` | Each module can be tested alone |

## Challenge Extensions

Once the basic game works, try adding:

1. **Difficulty levels** -- Easy, Medium, Hard questions
2. **Categories** -- Group questions by topic
3. **Timer** -- Add a time limit per question using `datetime`
4. **High scores** -- Save scores to a file
5. **More questions** -- Add your own questions to `questions.py`
6. **Hints** -- Give the player a hint option that eliminates one wrong answer
