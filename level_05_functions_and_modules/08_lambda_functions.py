# ============================================
# Level 5 - Lesson 8: Lambda Functions
# ============================================
# Real-life analogy: Think of a sticky note vs a full recipe card.
#
# A RECIPE CARD (regular function) has a title, ingredients list,
# step-by-step instructions -- it lives in your recipe box and you
# use it over and over.
#
# A STICKY NOTE (lambda) has one quick instruction: "Add salt to
# taste" or "Double the amount." You stick it on something, use it
# once, and throw it away. It's too small for a complex recipe, but
# perfect for a quick, simple instruction.
#
# Lambda functions are Python's sticky notes -- tiny, unnamed,
# one-line functions for simple tasks.
#
# What you'll learn:
# - What lambda is (a tiny one-line function)
# - Syntax: lambda arguments: expression
# - When to use them (sorting, filtering, mapping)
# - Lambda vs regular function
# ============================================


# --- THE CODE ---

# ---- Your first lambda ----
print("--- Your first lambda ---\n")

# Regular function:
def double(x):
    return x * 2

# Same thing as a lambda:
double_lambda = lambda x: x * 2

print(f"Regular function: double(5) = {double(5)}")
print(f"Lambda function:  double_lambda(5) = {double_lambda(5)}")

# Both do the EXACT same thing. The lambda is just shorter.
# Let's break down the syntax:
#
#   lambda x: x * 2
#   ^^^^^^ ^  ^^^^^
#   |      |  |
#   |      |  The expression (what to return -- no "return" keyword needed!)
#   |      The argument(s)
#   The keyword that says "this is a lambda"

# More examples:
add = lambda a, b: a + b
is_positive = lambda n: n > 0
say_hello = lambda name: f"Hello, {name}!"

print(f"add(3, 7) = {add(3, 7)}")
print(f"is_positive(-5) = {is_positive(-5)}")
print(f"say_hello('Alice') = {say_hello('Alice')}")


# ---- Lambda with no arguments ----
print("\n--- Lambda with no arguments ---\n")

get_pi = lambda: 3.14159
greet = lambda: "Hello, World!"

print(f"get_pi() = {get_pi()}")
print(f"greet() = {greet()}")


# ---- Where lambdas REALLY shine: sorting ----
print("\n--- Sorting with lambda ---\n")

# Imagine you have a list of students (name, grade):
students = [
    ("Alice", 88),
    ("Bob", 95),
    ("Charlie", 72),
    ("Diana", 91),
    ("Eve", 85),
]

# Sort by grade (the second item in each tuple):
students_by_grade = sorted(students, key=lambda student: student[1])
print("Sorted by grade (lowest first):")
for name, grade in students_by_grade:
    print(f"  {name}: {grade}")

print()

# Sort by grade (highest first):
students_by_grade_desc = sorted(students, key=lambda student: student[1], reverse=True)
print("Sorted by grade (highest first):")
for name, grade in students_by_grade_desc:
    print(f"  {name}: {grade}")

print()

# Sort by name length:
students_by_name_len = sorted(students, key=lambda student: len(student[0]))
print("Sorted by name length:")
for name, grade in students_by_name_len:
    print(f"  {name} ({len(name)} letters): {grade}")

# The "key" parameter says: "Before comparing items, transform each
# one using this function." Lambda is perfect here because we need
# a tiny function that we'll only use once.


# ---- Filtering with lambda ----
print("\n--- Filtering with lambda ---\n")

# filter() keeps only items that pass a test.
# filter(function, iterable) --> items where function returns True

numbers = [1, -3, 5, -7, 9, -2, 4, -6, 8]

# Keep only positive numbers:
positive = list(filter(lambda x: x > 0, numbers))
print(f"Original: {numbers}")
print(f"Positive: {positive}")

# Keep only even numbers:
evens = list(filter(lambda x: x % 2 == 0, numbers))
print(f"Evens:    {evens}")

print()

# Filter with strings:
words = ["apple", "hi", "banana", "go", "strawberry", "ok", "watermelon"]
long_words = list(filter(lambda w: len(w) > 4, words))
print(f"All words:  {words}")
print(f"Long words: {long_words}")


# ---- Mapping with lambda ----
print("\n--- Mapping with lambda ---\n")

# map() applies a function to every item in a list.
# map(function, iterable) --> transformed items

numbers = [1, 2, 3, 4, 5]

# Double every number:
doubled = list(map(lambda x: x * 2, numbers))
print(f"Original: {numbers}")
print(f"Doubled:  {doubled}")

# Square every number:
squared = list(map(lambda x: x ** 2, numbers))
print(f"Squared:  {squared}")

print()

# Convert temperatures (Celsius to Fahrenheit):
celsius = [0, 20, 37, 100]
fahrenheit = list(map(lambda c: round(c * 9/5 + 32, 1), celsius))
print(f"Celsius:    {celsius}")
print(f"Fahrenheit: {fahrenheit}")

print()

# Map with strings:
names = ["alice", "bob", "charlie"]
capitalized = list(map(lambda name: name.capitalize(), names))
print(f"Original:    {names}")
print(f"Capitalized: {capitalized}")


# ---- Combining filter and map ----
print("\n--- Combining filter and map ---\n")

# Get the squares of only the positive numbers:
mixed_numbers = [-3, -1, 0, 2, 4, -5, 7]

# Step 1: Filter out non-positive
# Step 2: Square the remaining
result = list(map(lambda x: x ** 2, filter(lambda x: x > 0, mixed_numbers)))
print(f"Original:          {mixed_numbers}")
print(f"Positive, squared: {result}")

# Note: In real code, a list comprehension is often cleaner:
result2 = [x ** 2 for x in mixed_numbers if x > 0]
print(f"Same with listcomp: {result2}")
# We'll learn list comprehensions in a later level!


# ---- Lambda with multiple arguments ----
print("\n--- Lambda with multiple arguments ---\n")

# Lambdas can take multiple arguments, just like regular functions:
add = lambda a, b: a + b
multiply = lambda a, b: a * b
full_name = lambda first, last: f"{first} {last}"
power = lambda base, exp: base ** exp

print(f"add(10, 20)           = {add(10, 20)}")
print(f"multiply(6, 7)        = {multiply(6, 7)}")
print(f"full_name('Ada', 'L') = {full_name('Ada', 'L')}")
print(f"power(2, 10)          = {power(2, 10)}")


# ---- Lambda with default arguments ----
print("\n--- Lambda with default arguments ---\n")

greet = lambda name, greeting="Hello": f"{greeting}, {name}!"

print(greet("Alice"))
print(greet("Bob", "Hey"))
print(greet("Charlie", "Good morning"))


# ---- Lambda vs regular function ----
print("\n--- Lambda vs regular function ---\n")

# Here's the same logic written both ways:

# REGULAR FUNCTION (recipe card):
def get_initials(name):
    """Return the initials of a full name."""
    parts = name.split()
    return "".join(part[0].upper() for part in parts)

# LAMBDA (sticky note) -- this would be messy as a lambda:
# get_initials_lambda = lambda name: "".join(part[0].upper() for part in name.split())
# ^ It works, but it's hard to read!

print(f"get_initials('Ada Lovelace') = {get_initials('Ada Lovelace')}")

# When to use a REGULAR FUNCTION:
# - The logic needs multiple lines
# - You need a docstring
# - You'll reuse it in many places
# - The logic is complex
# - You want a descriptive name

# When to use a LAMBDA:
# - It's a simple, one-line operation
# - You need it only once (like in sorted, filter, map)
# - It's clear what it does without a name
# - A full function would be overkill

print()
print("Lambda is best for:")
print("  - Sorting keys:    sorted(data, key=lambda x: x[1])")
print("  - Filtering:       filter(lambda x: x > 0, numbers)")
print("  - Mapping:         map(lambda x: x * 2, numbers)")
print("  - Quick callbacks: button.on_click(lambda: print('Clicked!'))")


# ---- Common mistakes with lambda ----
print("\n--- Common mistakes ---\n")

# MISTAKE 1: Assigning a lambda to a variable as a habit.
# If you're going to name it, just use def!

# Bad:
my_func = lambda x: x + 1

# Good:
def add_one(x):
    return x + 1

print(f"Both work: {my_func(5)} and {add_one(5)}")
print("But 'def' is preferred when you're naming the function.\n")

# MISTAKE 2: Trying to put statements in a lambda.
# Lambdas can only have ONE EXPRESSION -- no if/else blocks, no
# assignments, no print statements that also return something.

# This WON'T work:
# broken = lambda x: if x > 0: return x   # SyntaxError!

# But you CAN use a conditional expression:
absolute = lambda x: x if x >= 0 else -x
print(f"absolute(-7) = {absolute(-7)}")
print(f"absolute(3)  = {absolute(3)}")

# MISTAKE 3: Making lambdas too complex.
# If your lambda is hard to read, use a regular function instead!


# ---- Practical example: sorting a dictionary ----
print("\n--- Practical: sorting real-world data ---\n")

products = [
    {"name": "Laptop", "price": 999.99, "rating": 4.5},
    {"name": "Mouse", "price": 29.99, "rating": 4.8},
    {"name": "Keyboard", "price": 79.99, "rating": 4.2},
    {"name": "Monitor", "price": 349.99, "rating": 4.7},
    {"name": "Headphones", "price": 59.99, "rating": 4.9},
]

# Sort by price (cheapest first):
by_price = sorted(products, key=lambda p: p["price"])
print("By price:")
for p in by_price:
    print(f"  ${p['price']:>7.2f} - {p['name']}")

print()

# Sort by rating (best first):
by_rating = sorted(products, key=lambda p: p["rating"], reverse=True)
print("By rating:")
for p in by_rating:
    print(f"  {p['rating']}/5.0 - {p['name']}")

print()

# Sort by name (alphabetical):
by_name = sorted(products, key=lambda p: p["name"])
print("By name:")
for p in by_name:
    print(f"  {p['name']}")


# --- WHAT JUST HAPPENED? ---
#
# Lambda functions are tiny, anonymous (unnamed), one-line functions.
#
# Syntax:
#   lambda arguments: expression
#
# They're the "sticky note" of Python functions:
#   - Quick to write
#   - Used once and thrown away
#   - Perfect for simple transformations
#   - Not meant for complex logic
#
# Most common uses:
#   - sorted(data, key=lambda x: ...)   -- custom sort order
#   - filter(lambda x: ..., data)       -- keep matching items
#   - map(lambda x: ..., data)          -- transform each item
#
# Lambda vs def:
#   - Lambda: one expression, no name, no docstring
#   - def: multiple lines, named, has docstring, reusable


# --- KEY TAKEAWAYS ---
# 1. Lambda creates a small anonymous function: lambda x: x * 2
# 2. It can only contain ONE expression (which is automatically returned).
# 3. Most useful with sorted(), filter(), and map().
# 4. If you need multiple lines, a name, or a docstring -- use def.
# 5. Don't make lambdas too complex. If it's hard to read, use def.
# 6. Think: sticky note (lambda) vs recipe card (def).
# 7. Lambdas CAN have multiple arguments and default values.


# --- TRY IT YOURSELF ---
# Challenge 1: Sort this list of names by their LAST letter:
#              names = ["Alice", "Bob", "Charlie", "Diana", "Eve"]
#              (Hint: key=lambda name: name[-1])
#
# Challenge 2: Use filter() with a lambda to keep only words that
#              start with a vowel from:
#              words = ["apple", "banana", "orange", "grape", "avocado"]
#
# Challenge 3: Use map() with a lambda to add "$" and format prices:
#              prices = [9.99, 24.50, 3.75, 149.00]
#              Result: ["$9.99", "$24.50", "$3.75", "$149.00"]
