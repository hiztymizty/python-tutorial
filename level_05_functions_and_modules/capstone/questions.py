"""
questions.py -- Quiz questions for the Quiz Game Engine.

This module contains all the quiz questions stored as a list of
dictionaries. Each question has:
    - "question": The question text
    - "choices": A dictionary of answer options (A, B, C, D)
    - "answer": The correct answer key (e.g., "B")
    - "explanation": A brief explanation of why that answer is correct

You can add your own questions by following the same format!
"""


# Each question is a dictionary with a consistent structure.
# This makes it easy to loop through them and display them.

QUESTIONS = [
    {
        "question": "What is the correct way to define a function in Python?",
        "choices": {
            "A": "function greet():",
            "B": "def greet():",
            "C": "fun greet():",
            "D": "define greet():",
        },
        "answer": "B",
        "explanation": "In Python, we use the 'def' keyword to define functions.",
    },
    {
        "question": "What does the 'return' keyword do in a function?",
        "choices": {
            "A": "Prints a value to the screen",
            "B": "Stops the program completely",
            "C": "Sends a value back to the caller",
            "D": "Creates a new variable",
        },
        "answer": "C",
        "explanation": "'return' sends a value back to wherever the function was called.",
    },
    {
        "question": "What is a default parameter?",
        "choices": {
            "A": "A parameter that must always be provided",
            "B": "A parameter with a pre-set value if none is given",
            "C": "The first parameter in a function",
            "D": "A parameter that can only be a string",
        },
        "answer": "B",
        "explanation": "Default parameters have a fallback value: def greet(name='World').",
    },
    {
        "question": "What does *args allow a function to accept?",
        "choices": {
            "A": "Only keyword arguments",
            "B": "Exactly two arguments",
            "C": "Any number of positional arguments",
            "D": "Only string arguments",
        },
        "answer": "C",
        "explanation": "*args collects any number of positional arguments into a tuple.",
    },
    {
        "question": "What is the scope of a variable defined inside a function?",
        "choices": {
            "A": "Global -- accessible everywhere",
            "B": "Local -- only accessible inside that function",
            "C": "Universal -- accessible in all files",
            "D": "Permanent -- it never gets deleted",
        },
        "answer": "B",
        "explanation": "Variables inside functions are local -- they only exist while the function runs.",
    },
    {
        "question": "What is a docstring?",
        "choices": {
            "A": "A type of comment that starts with #",
            "B": "A string that names the function",
            "C": "A triple-quoted string documenting a function",
            "D": "A string that runs the function",
        },
        "answer": "C",
        "explanation": "Docstrings use triple quotes and describe what a function does.",
    },
    {
        "question": "What is a lambda function?",
        "choices": {
            "A": "A function that takes no arguments",
            "B": "A small, anonymous one-line function",
            "C": "A function that only works with lists",
            "D": "A function imported from the lambda module",
        },
        "answer": "B",
        "explanation": "Lambda creates a small anonymous function: lambda x: x * 2",
    },
    {
        "question": "Which import style is generally discouraged?",
        "choices": {
            "A": "import math",
            "B": "from math import sqrt",
            "C": "import math as m",
            "D": "from math import *",
        },
        "answer": "D",
        "explanation": "'from module import *' can cause name collisions and makes code hard to read.",
    },
    {
        "question": "What does math.sqrt(25) return?",
        "choices": {
            "A": "25",
            "B": "5.0",
            "C": "625",
            "D": "12.5",
        },
        "answer": "B",
        "explanation": "math.sqrt() returns the square root. The square root of 25 is 5.0.",
    },
    {
        "question": "What does 'if __name__ == \"__main__\"' check?",
        "choices": {
            "A": "If the module has a main function",
            "B": "If Python is installed correctly",
            "C": "If the file is being run directly (not imported)",
            "D": "If the file has no errors",
        },
        "answer": "C",
        "explanation": "__name__ is '__main__' when a file is run directly, not when imported.",
    },
    {
        "question": "What is a module in Python?",
        "choices": {
            "A": "A type of variable",
            "B": "A .py file containing reusable code",
            "C": "A built-in function",
            "D": "A special kind of loop",
        },
        "answer": "B",
        "explanation": "Any .py file is a module. It can contain functions, variables, and classes.",
    },
    {
        "question": "Which module would you use to get today's date?",
        "choices": {
            "A": "math",
            "B": "random",
            "C": "os",
            "D": "datetime",
        },
        "answer": "D",
        "explanation": "The datetime module handles dates and times: datetime.date.today().",
    },
]


def get_all_questions():
    """
    Return the complete list of quiz questions.

    Returns:
        list: A list of question dictionaries.
    """
    return QUESTIONS.copy()


def get_question_count():
    """
    Return the total number of available questions.

    Returns:
        int: The number of questions.
    """
    return len(QUESTIONS)


def get_questions_subset(count):
    """
    Return a random subset of questions.

    Parameters:
        count (int): How many questions to return. If greater than
            the total available, returns all questions.

    Returns:
        list: A list of randomly selected question dictionaries.
    """
    import random
    all_q = QUESTIONS.copy()
    random.shuffle(all_q)
    return all_q[:count]


# When run directly, show a summary of all questions
if __name__ == "__main__":
    print("=== Questions Module ===\n")
    print(f"Total questions available: {get_question_count()}\n")

    for i, q in enumerate(QUESTIONS, 1):
        print(f"Q{i}: {q['question']}")
        for key, value in q["choices"].items():
            marker = " *" if key == q["answer"] else ""
            print(f"     {key}) {value}{marker}")
        print()
