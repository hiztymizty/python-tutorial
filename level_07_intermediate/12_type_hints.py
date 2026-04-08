# ============================================
# Level 7 - Lesson 12: Type Hints
# ============================================
# Real-life analogy: LABELS ON KITCHEN CONTAINERS.
#
# Imagine a kitchen with dozens of clear containers. They could hold
# flour, sugar, salt, baking powder — they all look similar. Without
# LABELS, you'd have to taste each one (and risk putting salt in
# your cookies!).
#
# Type hints are LABELS for your code. They tell you (and your tools):
# "This container holds a string" or "This function returns a number."
# Python won't ENFORCE them (it's still dynamically typed), but they
# help YOU, your teammates, and your IDE catch mistakes early.
#
# What you'll learn:
# - What type hints are and why they matter
# - Basic syntax: def greet(name: str) -> str:
# - Common types: int, str, float, bool, list, dict, etc.
# - Optional, Union from typing
# - Why use them (IDE support, documentation, fewer bugs)
# ============================================


# ============================================
# PART 1: What Are Type Hints?
# ============================================

print("=" * 50)
print("PART 1: What are type hints?")
print("=" * 50)

# Python is "dynamically typed" — variables can hold ANY type.

x = 42          # x is an int
x = "hello"     # now x is a string  (Python doesn't care!)

# Type hints let you ANNOTATE what type you EXPECT.
# Python doesn't enforce them — they're just notes.

# --- Without type hints ---
def greet_no_hints(name):
    return f"Hello, {name}!"

# What type should 'name' be? String? Number? List?
# You have to READ the code to figure it out.

# --- With type hints ---
def greet_with_hints(name: str) -> str:
    return f"Hello, {name}!"

# Now it's CLEAR: name should be a string, function returns a string.

print(greet_with_hints("Alice"))    # Works perfectly
print(greet_with_hints(42))         # Also works! Python doesn't enforce.

# --- WHAT JUST HAPPENED? ---
# name: str     = "name should be a string"
# -> str        = "this function returns a string"
# But Python STILL allows you to pass 42 — type hints are just HINTS.
# Tools like mypy, PyCharm, and VS Code use them to warn you about mistakes.


# ============================================
# PART 2: Basic Type Hints
# ============================================

print("\n" + "=" * 50)
print("PART 2: Basic type hints")
print("=" * 50)

# --- Variable annotations ---
name: str = "Alice"
age: int = 30
height: float = 5.7
is_student: bool = True

print(f"name: {name} (type: {type(name).__name__})")
print(f"age: {age} (type: {type(age).__name__})")
print(f"height: {height} (type: {type(height).__name__})")
print(f"is_student: {is_student} (type: {type(is_student).__name__})")

# --- Function annotations ---
def add(a: int, b: int) -> int:
    """Add two integers."""
    return a + b

def is_adult(age: int) -> bool:
    """Check if age makes someone an adult."""
    return age >= 18

def repeat_string(text: str, times: int) -> str:
    """Repeat a string multiple times."""
    return text * times

print(f"\nadd(3, 5) = {add(3, 5)}")
print(f"is_adult(20) = {is_adult(20)}")
print(f"repeat_string('ha', 3) = {repeat_string('ha', 3)}")


# ============================================
# PART 3: Collection Type Hints
# ============================================

print("\n" + "=" * 50)
print("PART 3: Collection type hints")
print("=" * 50)

# For collections, you can specify what's INSIDE them.
# Python 3.9+: use built-in types directly: list[int], dict[str, int]
# Python 3.8 and below: import from typing: List[int], Dict[str, int]

# --- Lists ---
def average(numbers: list[float]) -> float:
    """Calculate the average of a list of numbers."""
    return sum(numbers) / len(numbers)

scores: list[int] = [92, 85, 78, 95]
print(f"Scores: {scores}")
print(f"Average: {average(scores):.1f}")

# --- Dictionaries ---
def print_grades(grades: dict[str, int]) -> None:
    """Print student grades. Returns nothing (None)."""
    for name, grade in grades.items():
        print(f"  {name}: {grade}")

student_grades: dict[str, int] = {"Alice": 92, "Bob": 85}
print("\nGrades:")
print_grades(student_grades)

# --- Tuples ---
def get_coordinates() -> tuple[float, float]:
    """Return an (x, y) coordinate pair."""
    return (3.14, 2.71)

coords: tuple[float, float] = get_coordinates()
print(f"\nCoordinates: {coords}")

# --- Sets ---
def unique_words(text: str) -> set[str]:
    """Get unique words from text."""
    return set(text.lower().split())

words: set[str] = unique_words("the cat sat on the mat")
print(f"Unique words: {words}")


# ============================================
# PART 4: Optional and Union
# ============================================

print("\n" + "=" * 50)
print("PART 4: Optional and Union")
print("=" * 50)

# Sometimes a value might be None, or could be one of several types.

# --- Optional: might be a value OR None ---
# Python 3.10+: use X | None
# Older Python: from typing import Optional

from typing import Optional

def find_user(user_id: int) -> Optional[str]:
    """Find a user by ID. Returns None if not found."""
    users = {1: "Alice", 2: "Bob", 3: "Charlie"}
    return users.get(user_id)     # Returns None if key doesn't exist

result: Optional[str] = find_user(1)
print(f"User 1: {result}")               # "Alice"

result = find_user(99)
print(f"User 99: {result}")              # None

# Python 3.10+ syntax (cleaner):
# def find_user(user_id: int) -> str | None:

# --- Union: one of several types ---
from typing import Union

def double(value: Union[int, float, str]) -> Union[int, float, str]:
    """Double a number or repeat a string."""
    if isinstance(value, (int, float)):
        return value * 2
    return value + value    # String concatenation

print(f"\ndouble(5) = {double(5)}")          # 10
print(f"double(3.14) = {double(3.14)}")      # 6.28
print(f"double('ha') = {double('ha')}")      # 'haha'

# Python 3.10+ syntax:
# def double(value: int | float | str) -> int | float | str:


# ============================================
# PART 5: More from the typing Module
# ============================================

print("\n" + "=" * 50)
print("PART 5: More typing tools")
print("=" * 50)

from typing import Any, Callable, Literal

# --- Any: literally any type ---
def log_value(value: Any) -> None:
    """Log any value — we don't care about the type."""
    print(f"  LOG: {value} (type: {type(value).__name__})")

log_value(42)
log_value("hello")
log_value([1, 2, 3])

# --- Callable: a function type ---
def apply_operation(func: Callable[[int, int], int], a: int, b: int) -> int:
    """Apply a function that takes two ints and returns an int."""
    return func(a, b)

result = apply_operation(lambda x, y: x + y, 3, 5)
print(f"\nCallable result: {result}")       # 8

# Callable[[arg_types], return_type]
# Callable[[int, int], int] means "function taking 2 ints, returning int"

# --- Literal: specific allowed values ---
def set_color(color: Literal["red", "green", "blue"]) -> str:
    """Set color — only red, green, or blue allowed."""
    return f"Color set to {color}"

print(f"\n{set_color('red')}")
# An IDE would warn if you called set_color("purple")


# ============================================
# PART 6: Type Hints for Classes
# ============================================

print("\n" + "=" * 50)
print("PART 6: Type hints in classes")
print("=" * 50)

class Student:
    def __init__(self, name: str, age: int, grades: list[int]) -> None:
        self.name: str = name
        self.age: int = age
        self.grades: list[int] = grades

    def average_grade(self) -> float:
        """Calculate average grade."""
        if not self.grades:
            return 0.0
        return sum(self.grades) / len(self.grades)

    def is_passing(self, threshold: int = 60) -> bool:
        """Check if student's average is above threshold."""
        return self.average_grade() >= threshold

    def __repr__(self) -> str:
        return f"Student(name='{self.name}', age={self.age})"

# Usage:
alice: Student = Student("Alice", 20, [92, 85, 78, 95])
print(f"Student: {alice}")
print(f"Average: {alice.average_grade():.1f}")
print(f"Passing: {alice.is_passing()}")


# ============================================
# PART 7: Type Aliases
# ============================================

print("\n" + "=" * 50)
print("PART 7: Type aliases")
print("=" * 50)

# When types get complex, create aliases (nicknames) for readability.

# Define type aliases
UserId = int
Username = str
UserRecord = dict[str, Union[str, int]]
UserList = list[UserRecord]

def get_user_list() -> UserList:
    """Get a list of user records."""
    return [
        {"name": "Alice", "age": 30, "role": "admin"},
        {"name": "Bob", "age": 25, "role": "user"},
    ]

def find_by_id(users: UserList, user_id: UserId) -> Optional[UserRecord]:
    """Find a user by their ID (index)."""
    if 0 <= user_id < len(users):
        return users[user_id]
    return None

users = get_user_list()
user = find_by_id(users, 0)
print(f"Found user: {user}")

# Type aliases make complex types READABLE:
# Without alias: dict[str, list[tuple[int, str]]]  (what??)
# With alias:    StudentGradeBook                   (clear!)


# ============================================
# PART 8: Why Use Type Hints?
# ============================================

print("\n" + "=" * 50)
print("PART 8: Why use type hints?")
print("=" * 50)

print("""
  1. IDE SUPPORT
     - Auto-completion: your IDE knows what methods are available
     - Error detection: IDE warns you BEFORE you run the code
     - Refactoring: safer to rename and change things

  2. DOCUMENTATION
     - Type hints ARE documentation — they tell you what a function expects
     - No need to read the function body to understand the interface

  3. BUG PREVENTION
     - Tools like mypy check types statically (without running code)
     - Catches "wrong type" bugs before they reach production

  4. TEAM COMMUNICATION
     - New team members understand code faster
     - Less ambiguity about what functions expect and return

  5. IMPORTANT NOTES
     - Type hints are OPTIONAL — Python doesn't enforce them
     - They don't affect runtime performance
     - Start simple: add hints to function signatures first
     - You don't need to annotate EVERYTHING
""")


# ============================================
# PART 9: Before and After — Adding Type Hints
# ============================================

print("=" * 50)
print("PART 9: Before and after")
print("=" * 50)

# --- BEFORE (no type hints) ---
def process_scores_before(scores, passing_grade=60):
    results = {}
    for name, score in scores:
        status = "Pass" if score >= passing_grade else "Fail"
        results[name] = {"score": score, "status": status}
    return results

# What are 'scores'? A list? Of what? Tuples? Dicts?
# What does it return? A dict of... what?

# --- AFTER (with type hints) ---
def process_scores_after(
    scores: list[tuple[str, int]],
    passing_grade: int = 60
) -> dict[str, dict[str, Union[int, str]]]:
    """Process student scores and return pass/fail results."""
    results: dict[str, dict[str, Union[int, str]]] = {}
    for name, score in scores:
        status: str = "Pass" if score >= passing_grade else "Fail"
        results[name] = {"score": score, "status": status}
    return results

# NOW we know:
# - scores is a list of (name, score) tuples
# - passing_grade is an int with default 60
# - returns a dict mapping name to {score, status}

data: list[tuple[str, int]] = [
    ("Alice", 92), ("Bob", 45), ("Charlie", 78)
]
results = process_scores_after(data)
for name, info in results.items():
    print(f"  {name}: {info}")


# ============================================
# PART 10: Running a Type Checker (mypy)
# ============================================

print("\n" + "=" * 50)
print("PART 10: Type checking with mypy")
print("=" * 50)

print("""
  To check types in your code, install mypy:
    pip install mypy

  Then run it on your file:
    mypy your_file.py

  Example errors mypy would catch:

    def greet(name: str) -> str:
        return f"Hello, {name}!"

    greet(42)   # mypy error: Argument 1 has incompatible type "int";
                #             expected "str"

    x: int = "hello"  # mypy error: Incompatible types in assignment
                       #             (expression has type "str", variable
                       #             has type "int")

  You can also add mypy to your IDE for real-time checking!
""")


# ============================================
# --- KEY TAKEAWAYS ---
# ============================================
# 1. Type hints ANNOTATE expected types — they don't enforce them
# 2. Basic syntax: variable: type = value, def func(arg: type) -> type:
# 3. Common types: int, str, float, bool, list[T], dict[K, V], tuple[T, ...]
# 4. Optional[T] = T or None, Union[T1, T2] = T1 or T2
# 5. Python 3.10+ lets you write T1 | T2 instead of Union
# 6. Type aliases make complex types readable
# 7. Benefits: IDE support, documentation, bug prevention, team clarity
# 8. Use mypy to check types without running your code
# 9. Start simple — add hints to function signatures first
#
# The kitchen label analogy:
# - Type hints = labels on containers (flour, sugar, salt)
# - Without labels = you have to taste-test everything (read all code)
# - mypy = a kitchen inspector who checks all labels are correct
# - Python itself = a chef who doesn't read labels (doesn't enforce types)
# ============================================


# ============================================
# --- TRY IT YOURSELF ---
# ============================================
# Exercise 1: Add type hints to this function:
#             def calculate_bmi(weight, height):
#                 return weight / (height ** 2)
#
# Exercise 2: Write a function with type hints that takes a list of
#             strings and returns a dict mapping each string to its
#             length. Only include strings longer than 3 characters.
#
# Exercise 3: Create a TypedDict (from typing) for a "Product" with
#             name (str), price (float), and in_stock (bool).
#
# Exercise 4: Add type hints to a class that represents a to-do
#             item with: title (str), done (bool), priority (int),
#             and an optional due_date (str or None).
# ============================================
