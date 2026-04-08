# ============================================
# Level 5 - Challenge 8: Rewrite as Lambdas
# ============================================
# Objective: Rewrite simple functions as lambda expressions
# and use lambdas with sorted(), filter(), and map().
# ============================================


# --- TASK 1: Convert to lambdas ---
# Rewrite each regular function as a lambda expression.

def double(x):
    return x * 2

def add(a, b):
    return a + b

def is_even(n):
    return n % 2 == 0

def last_char(word):
    return word[-1]

def full_name(first, last):
    return f"{first} {last}"

# Your lambdas here:
# double_l = lambda x: ...
# add_l = lambda a, b: ...
# is_even_l = lambda n: ...
# last_char_l = lambda word: ...
# full_name_l = lambda first, last: ...


# --- TASK 2: Sorting with lambdas ---
# Sort the following data using sorted() with a lambda key:

students = [
    {"name": "Alice", "grade": 88, "age": 20},
    {"name": "Bob", "grade": 95, "age": 22},
    {"name": "Charlie", "grade": 72, "age": 19},
    {"name": "Diana", "grade": 91, "age": 21},
    {"name": "Eve", "grade": 85, "age": 20},
]

# a) Sort by grade (highest first)
# b) Sort by age (youngest first)
# c) Sort by name length (shortest first)


# --- TASK 3: Filtering with lambdas ---
numbers = [12, -7, 3, -2, 18, 0, -5, 9, 14, -1, 6]

# a) Keep only positive numbers
# b) Keep only even numbers
# c) Keep only numbers greater than 10

words = ["Python", "is", "an", "amazing", "programming", "language"]

# d) Keep only words with more than 3 letters
# e) Keep only words that start with a lowercase letter


# --- TASK 4: Mapping with lambdas ---
prices = [19.99, 45.50, 8.75, 124.00, 3.25]

# a) Add 10% tax to each price
# b) Format each price as a string: "$19.99"
# c) Round each price to the nearest dollar


# --- TASK 5: Combine filter + map ---
scores = [45, 82, 91, 53, 78, 95, 60, 38, 87, 72]

# Filter out failing scores (below 60), then convert to letter grades:
# 90+: "A", 80+: "B", 70+: "C", 60+: "D"


# ============================================
# SOLUTIONS
# ============================================
#
#
#
#
#
#
#
#
#
#
#
#
#
#

# --- SOLUTIONS ---

print("=== Challenge 8 Solutions ===\n")

# TASK 1:
print("--- Task 1: Convert to lambdas ---")
double_l = lambda x: x * 2
add_l = lambda a, b: a + b
is_even_l = lambda n: n % 2 == 0
last_char_l = lambda word: word[-1]
full_name_l = lambda first, last: f"{first} {last}"

print(f"double_l(5) = {double_l(5)}")
print(f"add_l(3, 7) = {add_l(3, 7)}")
print(f"is_even_l(4) = {is_even_l(4)}")
print(f"is_even_l(7) = {is_even_l(7)}")
print(f"last_char_l('hello') = {last_char_l('hello')}")
print(f"full_name_l('Ada', 'Lovelace') = {full_name_l('Ada', 'Lovelace')}")

# TASK 2:
print("\n--- Task 2: Sorting with lambdas ---")

# a) By grade (highest first)
by_grade = sorted(students, key=lambda s: s["grade"], reverse=True)
print("By grade (highest first):")
for s in by_grade:
    print(f"  {s['name']}: {s['grade']}")

# b) By age (youngest first)
by_age = sorted(students, key=lambda s: s["age"])
print("By age (youngest first):")
for s in by_age:
    print(f"  {s['name']}: {s['age']}")

# c) By name length
by_name_len = sorted(students, key=lambda s: len(s["name"]))
print("By name length:")
for s in by_name_len:
    print(f"  {s['name']} ({len(s['name'])} letters)")

# TASK 3:
print("\n--- Task 3: Filtering with lambdas ---")
numbers = [12, -7, 3, -2, 18, 0, -5, 9, 14, -1, 6]

positive = list(filter(lambda x: x > 0, numbers))
print(f"Positive: {positive}")

evens = list(filter(lambda x: x % 2 == 0, numbers))
print(f"Even: {evens}")

over_ten = list(filter(lambda x: x > 10, numbers))
print(f"Over 10: {over_ten}")

words = ["Python", "is", "an", "amazing", "programming", "language"]

long_words = list(filter(lambda w: len(w) > 3, words))
print(f"Long words (>3): {long_words}")

lowercase_start = list(filter(lambda w: w[0].islower(), words))
print(f"Lowercase start: {lowercase_start}")

# TASK 4:
print("\n--- Task 4: Mapping with lambdas ---")
prices = [19.99, 45.50, 8.75, 124.00, 3.25]

with_tax = list(map(lambda p: round(p * 1.10, 2), prices))
print(f"Original: {prices}")
print(f"With 10% tax: {with_tax}")

formatted = list(map(lambda p: f"${p:.2f}", prices))
print(f"Formatted: {formatted}")

rounded = list(map(lambda p: round(p), prices))
print(f"Rounded: {rounded}")

# TASK 5:
print("\n--- Task 5: Filter + Map combined ---")
scores = [45, 82, 91, 53, 78, 95, 60, 38, 87, 72]

def score_to_letter(score):
    if score >= 90: return "A"
    elif score >= 80: return "B"
    elif score >= 70: return "C"
    else: return "D"

passing_scores = list(filter(lambda s: s >= 60, scores))
letter_grades = list(map(lambda s: f"{s} -> {score_to_letter(s)}", passing_scores))

print(f"All scores: {scores}")
print(f"Passing scores: {passing_scores}")
print("Letter grades:")
for grade in letter_grades:
    print(f"  {grade}")
