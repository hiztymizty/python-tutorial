"""
display.py -- Display and formatting functions for the Quiz Game Engine.

This module handles all the visual output: welcome screens, question
display, result formatting, and decorative elements. Keeping display
logic separate from game logic makes the code cleaner and easier to
change.
"""

import datetime


def print_separator(char="=", length=50):
    """
    Print a decorative separator line.

    Parameters:
        char (str): The character to repeat. Defaults to '='.
        length (int): How many characters wide. Defaults to 50.
    """
    print(char * length)


def print_welcome():
    """Print the welcome screen for the quiz game."""
    print_separator()
    print("       PYTHON QUIZ GAME ENGINE")
    print("       Level 5 Capstone Project")
    print_separator()
    print()
    print("  Test your knowledge of Python functions")
    print("  and modules!")
    print()
    now = datetime.datetime.now()
    print(f"  Date: {now.strftime('%A, %B %d, %Y')}")
    print(f"  Time: {now.strftime('%I:%M %p')}")
    print()
    print_separator()
    print()


def print_question(question_num, total_questions, question_data):
    """
    Display a single quiz question with its choices.

    Parameters:
        question_num (int): The current question number (1-based).
        total_questions (int): The total number of questions.
        question_data (dict): A question dictionary with 'question'
            and 'choices' keys.
    """
    print_separator("-", 50)
    print(f"  Question {question_num} of {total_questions}")
    print_separator("-", 50)
    print()
    print(f"  {question_data['question']}")
    print()

    for key in sorted(question_data["choices"].keys()):
        print(f"    {key}) {question_data['choices'][key]}")
    print()


def print_answer_result(is_correct, correct_answer, explanation=""):
    """
    Display whether the player's answer was correct or incorrect.

    Parameters:
        is_correct (bool): True if the answer was correct.
        correct_answer (str): The correct answer letter (e.g., "B").
        explanation (str): Optional explanation of the answer.
    """
    if is_correct:
        print("  >>> CORRECT! <<<")
    else:
        print(f"  >>> INCORRECT! The answer was: {correct_answer} <<<")

    if explanation:
        print(f"  Explanation: {explanation}")
    print()


def print_progress(current, total, correct_so_far):
    """
    Display a simple progress indicator.

    Parameters:
        current (int): Current question number.
        total (int): Total number of questions.
        correct_so_far (int): Number of correct answers so far.
    """
    filled = int((current / total) * 20)
    bar = "#" * filled + "-" * (20 - filled)
    print(f"  Progress: [{bar}] {current}/{total} | Score: {correct_so_far}/{current}")
    print()


def print_final_report(report):
    """
    Display the final score report in a formatted way.

    Parameters:
        report (dict): A report dictionary from scoring.generate_report()
            containing: correct_count, incorrect_count, total_questions,
            percentage, grade, encouragement, correct_questions,
            incorrect_questions.
    """
    print()
    print_separator("=", 50)
    print("           FINAL RESULTS")
    print_separator("=", 50)
    print()

    # Score summary
    print(f"  Score:      {report['correct_count']} / {report['total_questions']}")
    print(f"  Percentage: {report['percentage']}%")
    print(f"  Grade:      {report['grade']}")
    print()

    # Visual score bar
    bar_length = 30
    filled = int((report['percentage'] / 100) * bar_length)
    bar = "#" * filled + "-" * (bar_length - filled)
    print(f"  [{bar}] {report['percentage']}%")
    print()

    # Encouragement
    print(f"  {report['encouragement']}")
    print()

    # Questions missed (if any)
    if report["incorrect_questions"]:
        print_separator("-", 50)
        print("  Questions to review:")
        print_separator("-", 50)
        for q in report["incorrect_questions"]:
            print(f"  - Q{q['question_num']}: {q['question']}")
        print()

    # Timestamp
    now = datetime.datetime.now()
    print(f"  Completed: {now.strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    print_separator("=", 50)


def print_goodbye():
    """Print the goodbye message."""
    print()
    print("  Thanks for playing the Python Quiz Game!")
    print("  Keep learning and come back to try again!")
    print()
    print_separator()


def get_valid_input(prompt, valid_options):
    """
    Get input from the user, ensuring it's one of the valid options.

    Parameters:
        prompt (str): The prompt to display to the user.
        valid_options (list): A list of acceptable input values.

    Returns:
        str: The user's valid input (uppercased).
    """
    while True:
        user_input = input(prompt).strip().upper()
        if user_input in valid_options:
            return user_input
        print(f"  Please enter one of: {', '.join(valid_options)}")


# When run directly, demo all the display functions
if __name__ == "__main__":
    print("=== Display Module - Demo Mode ===\n")

    # Demo the welcome screen
    print_welcome()

    # Demo a question
    sample_question = {
        "question": "What keyword defines a function in Python?",
        "choices": {
            "A": "function",
            "B": "def",
            "C": "fun",
            "D": "define",
        },
        "answer": "B",
        "explanation": "The 'def' keyword is used to define functions.",
    }
    print_question(1, 5, sample_question)

    # Demo answer results
    print_answer_result(True, "B", "The 'def' keyword defines functions.")
    print_answer_result(False, "B", "The 'def' keyword defines functions.")

    # Demo progress
    print_progress(3, 5, 2)

    # Demo final report
    sample_report = {
        "correct_count": 4,
        "incorrect_count": 1,
        "total_questions": 5,
        "percentage": 80.0,
        "grade": "B",
        "encouragement": "Great job! You have a solid understanding!",
        "correct_questions": [
            {"question_num": 1, "question": "Sample Q1"},
            {"question_num": 2, "question": "Sample Q2"},
        ],
        "incorrect_questions": [
            {"question_num": 3, "question": "Sample Q3"},
        ],
    }
    print_final_report(sample_report)
    print_goodbye()
