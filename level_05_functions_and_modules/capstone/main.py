"""
main.py -- Main game loop for the Quiz Game Engine.

This is the entry point for the quiz game. It ties together all
the other modules:
    - questions.py: provides the quiz questions
    - scoring.py: tracks and calculates the score
    - display.py: handles all formatted output

Run this file to play the game:
    python main.py
"""

import random

# Import from our own modules
from questions import get_all_questions, get_question_count, get_questions_subset
from scoring import create_score_tracker, record_answer, get_score, generate_report
from display import (
    print_welcome,
    print_question,
    print_answer_result,
    print_progress,
    print_final_report,
    print_goodbye,
    get_valid_input,
    print_separator,
)


def ask_question(question_num, total_questions, question_data, tracker):
    """
    Present a single question and process the player's answer.

    Parameters:
        question_num (int): The current question number (1-based).
        total_questions (int): The total number of questions.
        question_data (dict): The question dictionary.
        tracker (dict): The score tracker.

    Returns:
        dict: The updated score tracker.
    """
    # Display the question
    print_question(question_num, total_questions, question_data)

    # Get the player's answer
    valid_choices = sorted(question_data["choices"].keys())
    answer = get_valid_input("  Your answer (A/B/C/D): ", valid_choices)

    # Check if correct
    is_correct = answer == question_data["answer"]

    # Show result
    print_answer_result(
        is_correct,
        question_data["answer"],
        question_data.get("explanation", ""),
    )

    # Record the answer
    record_answer(
        tracker,
        question_num,
        is_correct,
        question_data["question"],
    )

    # Show progress
    correct_so_far = get_score(tracker)[0]
    print_progress(question_num, total_questions, correct_so_far)

    return tracker


def select_quiz_mode():
    """
    Let the player choose how many questions to answer.

    Returns:
        int: The number of questions to play.
    """
    total_available = get_question_count()

    print(f"  There are {total_available} questions available.\n")
    print("  How many would you like to answer?")
    print(f"    A) All {total_available} questions")
    print("    B) Quick quiz (5 questions)")
    print("    C) Mini quiz (3 questions)")
    print()

    choice = get_valid_input("  Your choice (A/B/C): ", ["A", "B", "C"])

    if choice == "A":
        return total_available
    elif choice == "B":
        return min(5, total_available)
    else:
        return min(3, total_available)


def play_quiz():
    """
    Run the complete quiz game from start to finish.

    This is the main game loop that:
    1. Shows the welcome screen
    2. Lets the player choose quiz length
    3. Asks each question
    4. Shows the final report
    """
    # Welcome
    print_welcome()

    # Choose quiz mode
    num_questions = select_quiz_mode()
    print()
    print_separator("-")
    print(f"  Starting quiz with {num_questions} questions. Good luck!")
    print_separator("-")
    print()

    # Get and shuffle questions
    questions = get_questions_subset(num_questions)

    # Create score tracker
    tracker = create_score_tracker()

    # Ask each question
    for i, question in enumerate(questions, 1):
        tracker = ask_question(i, num_questions, question, tracker)

    # Generate and display final report
    report = generate_report(tracker)
    print_final_report(report)

    # Goodbye
    print_goodbye()


def play_again_prompt():
    """
    Ask if the player wants to play again.

    Returns:
        bool: True if they want to play again, False otherwise.
    """
    choice = get_valid_input("  Play again? (Y/N): ", ["Y", "N"])
    return choice == "Y"


# --- Main entry point ---
if __name__ == "__main__":
    while True:
        play_quiz()

        if not play_again_prompt():
            print("\n  See you next time! Keep coding!")
            print()
            break
        print("\n")
