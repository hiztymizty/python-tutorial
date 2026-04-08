# ============================================
# Level 7 - Lesson 7: Dict & Set Comprehensions
# ============================================
# Real-life analogy: CUSTOM CATALOGS AND COLLECTIONS.
#
# List comprehensions build lists. But what if you want to build
# a dictionary (a catalog where each item has a label) or a set
# (a collection where every item is unique)?
#
# - Dict comprehension = building a product catalog:
#   "For each product, record its name and price."
# - Set comprehension = building a guest list:
#   "Collect all unique names from the sign-in sheets."
#
# What you'll learn:
# - Dictionary comprehension syntax: {key: value for item in iterable}
# - Set comprehension syntax: {expression for item in iterable}
# - Practical examples of each
# ============================================


# ============================================
# PART 1: Dictionary Comprehension Basics
# ============================================

print("=" * 50)
print("PART 1: Dictionary comprehension basics")
print("=" * 50)

# Syntax:
#   {KEY_EXPR: VALUE_EXPR for ITEM in ITERABLE}

# --- The OLD way ---
names = ["alice", "bob", "charlie"]
name_lengths_old = {}
for name in names:
    name_lengths_old[name] = len(name)
print(f"Old way: {name_lengths_old}")

# --- The NEW way (dict comprehension) ---
name_lengths_new = {name: len(name) for name in names}
print(f"New way: {name_lengths_new}")
# {'alice': 5, 'bob': 3, 'charlie': 7}

# --- WHAT JUST HAPPENED? ---
# {name: len(name)  for name in names}
#  ^^^^^^^^^^^^^^   ^^^^^^^^^^^^^^^^^
#  key: value       where items come from
#
# Read it as: "Give me name as key and its length as value,
#              for each name in names"


# ============================================
# PART 2: Dict Comprehension with Conditions
# ============================================

print("\n" + "=" * 50)
print("PART 2: Dict comprehension with conditions")
print("=" * 50)

# Same filtering syntax as list comprehensions:
#   {KEY: VALUE for ITEM in ITERABLE if CONDITION}

# --- Example 1: Only passing students ---
grades = {"Alice": 92, "Bob": 45, "Charlie": 78, "Diana": 55, "Eve": 88}

passing = {name: grade for name, grade in grades.items() if grade >= 60}
print(f"Passing: {passing}")
# {'Alice': 92, 'Charlie': 78, 'Eve': 88}

# --- Example 2: Expensive items only ---
prices = {"apple": 1.50, "steak": 12.99, "bread": 2.50, "caviar": 89.99, "milk": 3.25}

expensive = {item: price for item, price in prices.items() if price > 5.00}
print(f"Expensive: {expensive}")
# {'steak': 12.99, 'caviar': 89.99}


# ============================================
# PART 3: Building Dicts from Two Lists
# ============================================

print("\n" + "=" * 50)
print("PART 3: Building dicts from two lists")
print("=" * 50)

# A very common pattern: combine two related lists into a dictionary.

# --- Using zip() ---
students = ["Alice", "Bob", "Charlie", "Diana"]
scores = [92, 85, 78, 95]

student_scores = {name: score for name, score in zip(students, scores)}
print(f"Student scores: {student_scores}")
# {'Alice': 92, 'Bob': 85, 'Charlie': 78, 'Diana': 95}

# Note: dict(zip(students, scores)) also works, but comprehensions
# let you transform or filter at the same time:

# Only students who scored above 80:
honor_roll = {name: score for name, score in zip(students, scores) if score > 80}
print(f"Honor roll: {honor_roll}")
# {'Alice': 92, 'Bob': 85, 'Diana': 95}


# ============================================
# PART 4: Transforming Dictionaries
# ============================================

print("\n" + "=" * 50)
print("PART 4: Transforming dictionaries")
print("=" * 50)

# --- Example 1: Swap keys and values ---
original = {"a": 1, "b": 2, "c": 3}
swapped = {value: key for key, value in original.items()}
print(f"Swapped: {swapped}")       # {1: 'a', 2: 'b', 3: 'c'}

# --- Example 2: Apply discount to all prices ---
menu = {"burger": 8.99, "fries": 3.99, "drink": 1.99, "salad": 6.99}
discounted = {item: round(price * 0.8, 2) for item, price in menu.items()}
print(f"20% off: {discounted}")

# --- Example 3: Uppercase all keys ---
config = {"host": "localhost", "port": "8080", "debug": "true"}
upper_config = {key.upper(): value for key, value in config.items()}
print(f"Upper keys: {upper_config}")
# {'HOST': 'localhost', 'PORT': '8080', 'DEBUG': 'true'}

# --- Example 4: Convert string values ---
string_data = {"width": "100", "height": "200", "depth": "50"}
int_data = {key: int(value) for key, value in string_data.items()}
print(f"Integer values: {int_data}")
# {'width': 100, 'height': 200, 'depth': 50}


# ============================================
# PART 5: Nested Dict Comprehension
# ============================================

print("\n" + "=" * 50)
print("PART 5: Nested dict comprehension")
print("=" * 50)

# --- Example: Multiplication table as a dict ---
mult_table = {i: {j: i * j for j in range(1, 6)} for i in range(1, 4)}
print("Multiplication table:")
for num, products in mult_table.items():
    print(f"  {num}: {products}")
# 1: {1: 1, 2: 2, 3: 3, 4: 4, 5: 5}
# 2: {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}
# 3: {1: 3, 2: 6, 3: 9, 4: 12, 5: 15}

# --- Example: Group students by grade letter ---
students_grades = {"Alice": 92, "Bob": 85, "Charlie": 71, "Diana": 95, "Eve": 68}

def grade_letter(score):
    if score >= 90: return "A"
    if score >= 80: return "B"
    if score >= 70: return "C"
    if score >= 60: return "D"
    return "F"

# Group by letter grade (this uses a regular loop — better for clarity)
grade_groups = {}
for name, score in students_grades.items():
    letter = grade_letter(score)
    if letter not in grade_groups:
        grade_groups[letter] = []
    grade_groups[letter].append(name)

print(f"Grade groups: {grade_groups}")


# ============================================
# PART 6: Set Comprehension Basics
# ============================================

print("\n" + "=" * 50)
print("PART 6: Set comprehension basics")
print("=" * 50)

# Sets = collections with NO DUPLICATES and NO ORDER.
# Set comprehension uses curly braces {} like dicts, but without the colon.

# Syntax:
#   {EXPRESSION for ITEM in ITERABLE}

# --- Example 1: Unique first letters ---
names = ["Alice", "Aaron", "Bob", "Barbara", "Charlie", "Cathy"]
first_letters = {name[0] for name in names}
print(f"First letters: {first_letters}")  # {'A', 'B', 'C'}
# Even though there are 6 names, only 3 unique first letters!

# --- Example 2: Unique word lengths ---
sentence = "the quick brown fox jumps over the lazy dog"
word_lengths = {len(word) for word in sentence.split()}
print(f"Unique word lengths: {sorted(word_lengths)}")  # [3, 4, 5]

# --- WHAT JUST HAPPENED? ---
# {len(word) for word in sentence.split()} looks like a list comprehension
# but uses {} instead of []. The result is a SET — no duplicates!


# ============================================
# PART 7: Set Comprehension with Conditions
# ============================================

print("\n" + "=" * 50)
print("PART 7: Set comprehension with conditions")
print("=" * 50)

# Same filtering syntax:
#   {EXPRESSION for ITEM in ITERABLE if CONDITION}

# --- Example 1: Even numbers only (unique) ---
numbers = [1, 2, 2, 3, 4, 4, 5, 6, 6, 7, 8]
even_unique = {n for n in numbers if n % 2 == 0}
print(f"Unique evens: {sorted(even_unique)}")  # [2, 4, 6, 8]

# --- Example 2: Vowels in a string ---
text = "Hello World, Python Programming is Fun!"
vowels_found = {char.lower() for char in text if char.lower() in "aeiou"}
print(f"Vowels used: {sorted(vowels_found)}")

# --- Example 3: Common elements between lists ---
list_a = [1, 2, 3, 4, 5]
list_b = [3, 4, 5, 6, 7]
common = {x for x in list_a if x in list_b}
print(f"Common elements: {sorted(common)}")  # [3, 4, 5]

# Note: You could also do set(list_a) & set(list_b) — but comprehensions
# let you add transformations.


# ============================================
# PART 8: Practical Examples
# ============================================

print("\n" + "=" * 50)
print("PART 8: Practical examples")
print("=" * 50)

# --- Example 1: Word frequency counter ---
text = "to be or not to be that is the question"
words = text.split()
word_freq = {word: words.count(word) for word in set(words)}
print(f"Word frequencies: {word_freq}")

# --- Example 2: Inventory from list of tuples ---
items = [("apple", 5), ("banana", 3), ("cherry", 8), ("apple", 2)]
# Last value wins for duplicates
inventory = {item: qty for item, qty in items}
print(f"Inventory: {inventory}")

# --- Example 3: Index lookup (value -> position) ---
fruits = ["apple", "banana", "cherry", "date", "elderberry"]
index_lookup = {fruit: i for i, fruit in enumerate(fruits)}
print(f"Index lookup: {index_lookup}")
# {'apple': 0, 'banana': 1, 'cherry': 2, 'date': 3, 'elderberry': 4}

# --- Example 4: Categorize numbers ---
numbers = range(1, 21)
categorized = {n: ("even" if n % 2 == 0 else "odd") for n in numbers}
print(f"Categories: {categorized}")

# --- Example 5: Unique domains from emails ---
emails = [
    "alice@gmail.com", "bob@yahoo.com", "charlie@gmail.com",
    "diana@outlook.com", "eve@yahoo.com", "frank@gmail.com"
]
domains = {email.split("@")[1] for email in emails}
print(f"Unique domains: {domains}")


# ============================================
# PART 9: Quick Comparison Chart
# ============================================

print("\n" + "=" * 50)
print("PART 9: Comparison chart")
print("=" * 50)

print("""
  Comprehension Type     Syntax                        Result Type
  -------------------    ----------------------------  -----------
  List comprehension     [expr for x in iterable]      list
  Dict comprehension     {k: v for x in iterable}      dict
  Set comprehension      {expr for x in iterable}      set
  Generator expression   (expr for x in iterable)      generator*

  * We'll learn about generators in Lesson 8!
""")

# KEY DIFFERENCE between dict and set comprehensions:
# - Dict: has a COLON  {key: value for ...}
# - Set:  NO colon     {value for ...}


# ============================================
# --- KEY TAKEAWAYS ---
# ============================================
# 1. Dict comprehension: {key: value for item in iterable}
# 2. Set comprehension: {expression for item in iterable}
# 3. Both support "if" conditions for filtering
# 4. zip() is great for combining two lists into a dict
# 5. Set comprehensions automatically remove duplicates
# 6. Use dict comprehensions to transform, filter, or build dicts
# 7. If it gets complex, use a regular loop instead!
#
# The analogy:
# - Dict comprehension = building a catalog (name -> price for each item)
# - Set comprehension  = building a guest list (unique names only!)
# ============================================


# ============================================
# --- TRY IT YOURSELF ---
# ============================================
# Exercise 1: Given a list of words, create a dict mapping each word
#             to its length. Filter to words with length > 3.
#
# Exercise 2: Given two lists (countries and capitals), create a
#             dictionary pairing them up. Then create a reversed
#             version (capital -> country).
#
# Exercise 3: Given a paragraph of text, use a set comprehension to
#             find all unique characters used (ignoring spaces).
#
# Exercise 4: Given a dict of student grades, create a new dict with
#             only students who scored above average.
# ============================================
