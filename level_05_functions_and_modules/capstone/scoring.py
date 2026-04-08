"""
scoring.py -- Score tracking and calculation for the Quiz Game Engine.

This module handles everything related to the player's score:
creating a score tracker, recording answers, and calculating
final results.
"""


def create_score_tracker():
    """
    Create a new empty score tracker.

    Returns:
        dict: A dictionary with lists for correct and incorrect answers,
              and a count of total questions answered.
    """
    return {
        "correct": [],
        "incorrect": [],
        "total_answered": 0,
    }


def record_answer(tracker, question_num, is_correct, question_text=""):
    """
    Record whether a question was answered correctly or not.

    Parameters:
        tracker (dict): The score tracker dictionary.
        question_num (int): The question number (1-based).
        is_correct (bool): True if the answer was correct.
        question_text (str): The question text for the report.

    Returns:
        dict: The updated score tracker.
    """
    entry = {"question_num": question_num, "question": question_text}

    if is_correct:
        tracker["correct"].append(entry)
    else:
        tracker["incorrect"].append(entry)

    tracker["total_answered"] += 1
    return tracker


def get_score(tracker):
    """
    Get the current score (number correct out of total).

    Parameters:
        tracker (dict): The score tracker dictionary.

    Returns:
        tuple: (correct_count, total_answered)
    """
    return len(tracker["correct"]), tracker["total_answered"]


def get_percentage(tracker):
    """
    Calculate the score as a percentage.

    Parameters:
        tracker (dict): The score tracker dictionary.

    Returns:
        float: The percentage score (0.0 to 100.0).
               Returns 0.0 if no questions were answered.
    """
    if tracker["total_answered"] == 0:
        return 0.0
    return (len(tracker["correct"]) / tracker["total_answered"]) * 100


def get_grade(percentage):
    """
    Convert a percentage score to a letter grade.

    Grading scale:
        90-100: A
        80-89:  B
        70-79:  C
        60-69:  D
        0-59:   F

    Parameters:
        percentage (float): The score percentage (0-100).

    Returns:
        str: A letter grade (A, B, C, D, or F).
    """
    if percentage >= 90:
        return "A"
    elif percentage >= 80:
        return "B"
    elif percentage >= 70:
        return "C"
    elif percentage >= 60:
        return "D"
    else:
        return "F"


def get_encouragement(percentage):
    """
    Return an encouraging message based on the score percentage.

    Parameters:
        percentage (float): The score percentage (0-100).

    Returns:
        str: An encouraging message.
    """
    if percentage == 100:
        return "PERFECT SCORE! You're a Python master!"
    elif percentage >= 90:
        return "Excellent work! You really know your stuff!"
    elif percentage >= 80:
        return "Great job! You have a solid understanding!"
    elif percentage >= 70:
        return "Good effort! A little more practice and you'll ace it!"
    elif percentage >= 60:
        return "Not bad! Review the topics you missed and try again."
    elif percentage >= 40:
        return "Keep learning! Go back and review the lessons."
    else:
        return "Don't give up! Re-read the lessons and try again."


def generate_report(tracker):
    """
    Generate a complete score report as a dictionary.

    Parameters:
        tracker (dict): The score tracker dictionary.

    Returns:
        dict: A report with score, percentage, grade, encouragement,
              and lists of correct/incorrect questions.
    """
    correct, total = get_score(tracker)
    percentage = get_percentage(tracker)
    grade = get_grade(percentage)

    return {
        "correct_count": correct,
        "incorrect_count": len(tracker["incorrect"]),
        "total_questions": total,
        "percentage": round(percentage, 1),
        "grade": grade,
        "encouragement": get_encouragement(percentage),
        "correct_questions": tracker["correct"],
        "incorrect_questions": tracker["incorrect"],
    }


# When run directly, test the scoring functions
if __name__ == "__main__":
    print("=== Scoring Module - Test Mode ===\n")

    # Create a tracker and simulate some answers
    tracker = create_score_tracker()

    # Simulate 10 questions (7 correct, 3 wrong)
    test_answers = [True, True, False, True, True, False, True, True, True, False]

    for i, is_correct in enumerate(test_answers, 1):
        record_answer(tracker, i, is_correct, f"Question {i}")

    # Show the report
    report = generate_report(tracker)

    print(f"Score: {report['correct_count']}/{report['total_questions']}")
    print(f"Percentage: {report['percentage']}%")
    print(f"Grade: {report['grade']}")
    print(f"Message: {report['encouragement']}")
    print()

    print("Correct questions:")
    for q in report["correct_questions"]:
        print(f"  Q{q['question_num']}: {q['question']}")

    print("\nIncorrect questions:")
    for q in report["incorrect_questions"]:
        print(f"  Q{q['question_num']}: {q['question']}")
