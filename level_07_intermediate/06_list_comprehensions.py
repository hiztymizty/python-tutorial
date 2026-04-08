# ============================================
# Level 7 - Lesson 6: List Comprehensions
# ============================================
# Real-life analogy: AN ASSEMBLY LINE WITH A FILTER.
#
# Imagine a factory assembly line. Raw materials go in one end,
# and finished products come out the other. But there's also a
# quality inspector in the middle who rejects bad items.
#
# A list comprehension is exactly that:
# - Take each item from a collection (the raw materials)
# - Optionally filter out items you don't want (the inspector)
# - Transform each item (the assembly process)
# - Collect the results in a new list (the finished products)
#
# All in ONE line of code!
#
# What you'll learn:
# - Basic list comprehension syntax
# - Adding conditions (filtering)
# - Nested comprehensions
# - When to use comprehensions vs regular loops
# ============================================


# ============================================
# PART 1: The Old Way vs The New Way
# ============================================

print("=" * 50)
print("PART 1: Old way vs list comprehensions")
print("=" * 50)

# TASK: Create a list of squares from 1 to 5

# --- The OLD way (regular loop) ---
squares_old = []
for x in range(1, 6):
    squares_old.append(x ** 2)
print(f"Old way: {squares_old}")

# --- The NEW way (list comprehension) ---
squares_new = [x ** 2 for x in range(1, 6)]
print(f"New way: {squares_new}")

# Both produce: [1, 4, 9, 16, 25]

# --- WHAT JUST HAPPENED? ---
# The list comprehension packs 3 lines into 1:
#   [x ** 2  for x in range(1, 6)]
#    ^^^^^   ^^^^^^^^^^^^^^^^^^^^
#    what    where items come from
#    to do
#    with
#    each
#
# Read it as: "Give me x squared, for each x in range 1 to 5"


# ============================================
# PART 2: Basic Syntax Breakdown
# ============================================

print("\n" + "=" * 50)
print("PART 2: Basic syntax")
print("=" * 50)

# The formula:
#   new_list = [EXPRESSION for ITEM in ITERABLE]
#
# EXPRESSION  = what to do with each item
# ITEM        = temporary variable name for each element
# ITERABLE    = where the items come from (list, range, string, etc.)

# --- Example 1: Double every number ---
numbers = [1, 2, 3, 4, 5]
doubled = [n * 2 for n in numbers]
print(f"Doubled: {doubled}")       # [2, 4, 6, 8, 10]

# --- Example 2: Convert to uppercase ---
names = ["alice", "bob", "charlie"]
upper_names = [name.upper() for name in names]
print(f"Uppercase: {upper_names}")  # ['ALICE', 'BOB', 'CHARLIE']

# --- Example 3: Get lengths of words ---
words = ["hello", "world", "python", "is", "awesome"]
lengths = [len(word) for word in words]
print(f"Lengths: {lengths}")        # [5, 5, 6, 2, 7]

# --- Example 4: Convert strings to integers ---
str_numbers = ["10", "20", "30", "40"]
int_numbers = [int(s) for s in str_numbers]
print(f"Integers: {int_numbers}")   # [10, 20, 30, 40]


# ============================================
# PART 3: Adding Conditions (The Filter)
# ============================================

print("\n" + "=" * 50)
print("PART 3: Filtering with conditions")
print("=" * 50)

# The extended formula:
#   new_list = [EXPRESSION for ITEM in ITERABLE if CONDITION]
#
# The "if CONDITION" part is the quality inspector — only items
# that pass the test get into the final list.

# --- Example 1: Only even numbers ---
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
evens = [n for n in numbers if n % 2 == 0]
print(f"Even numbers: {evens}")     # [2, 4, 6, 8, 10]

# Read it as: "Give me n, for each n in numbers, IF n is even"

# --- Example 2: Words longer than 4 letters ---
words = ["hi", "hello", "hey", "greetings", "yo", "welcome"]
long_words = [word for word in words if len(word) > 4]
print(f"Long words: {long_words}")  # ['hello', 'greetings', 'welcome']

# --- Example 3: Filter AND transform ---
# Get squares of only the even numbers
numbers = range(1, 11)
even_squares = [n ** 2 for n in numbers if n % 2 == 0]
print(f"Even squares: {even_squares}")  # [4, 16, 36, 64, 100]

# --- Example 4: Remove empty strings ---
data = ["Alice", "", "Bob", "", "", "Charlie"]
clean_data = [name for name in data if name]  # Empty string is "falsy"
print(f"Clean data: {clean_data}")  # ['Alice', 'Bob', 'Charlie']

# --- Example 5: Numbers in a specific range ---
scores = [45, 82, 91, 33, 75, 68, 99, 54]
passing = [score for score in scores if score >= 60]
print(f"Passing scores: {passing}")  # [82, 91, 75, 68, 99]


# ============================================
# PART 4: if-else in Comprehensions
# ============================================

print("\n" + "=" * 50)
print("PART 4: if-else (transform based on condition)")
print("=" * 50)

# Important: if-else goes BEFORE "for" (it's part of the expression)
# Plain "if" goes AFTER "for" (it's a filter)

# --- if-else syntax ---
# [VALUE_IF_TRUE if CONDITION else VALUE_IF_FALSE for ITEM in ITERABLE]

# --- Example 1: Label numbers as even/odd ---
numbers = [1, 2, 3, 4, 5]
labels = ["even" if n % 2 == 0 else "odd" for n in numbers]
print(f"Labels: {labels}")  # ['odd', 'even', 'odd', 'even', 'odd']

# --- Example 2: Cap scores at 100 ---
raw_scores = [85, 105, 92, 110, 78, 130]
capped = [min(score, 100) for score in raw_scores]
print(f"Capped scores: {capped}")  # [85, 100, 92, 100, 78, 100]

# Alternative with if-else:
capped_v2 = [100 if score > 100 else score for score in raw_scores]
print(f"Capped v2: {capped_v2}")   # Same result

# --- Example 3: Pass/Fail ---
grades = [82, 45, 91, 58, 73, 39]
results = ["Pass" if g >= 60 else "Fail" for g in grades]
print(f"Results: {results}")  # ['Pass', 'Fail', 'Pass', 'Fail', 'Pass', 'Fail']


# ============================================
# PART 5: Working with Strings
# ============================================

print("\n" + "=" * 50)
print("PART 5: String comprehensions")
print("=" * 50)

# Strings are iterable, so you can use them in comprehensions!

# --- Example 1: Get all vowels from a string ---
sentence = "Hello World, Python is Amazing!"
vowels = [char for char in sentence if char.lower() in "aeiou"]
print(f"Vowels: {vowels}")

# --- Example 2: Remove digits from a string ---
messy = "H3ll0 W0rld! Pyth0n 1s gr3at!"
clean = "".join([char for char in messy if not char.isdigit()])
print(f"Cleaned: {clean}")

# --- Example 3: Split and process ---
csv_line = "  Alice , 25 , Engineer , New York  "
fields = [field.strip() for field in csv_line.split(",")]
print(f"Fields: {fields}")  # ['Alice', '25', 'Engineer', 'New York']


# ============================================
# PART 6: Nested Comprehensions (Briefly!)
# ============================================

print("\n" + "=" * 50)
print("PART 6: Nested comprehensions")
print("=" * 50)

# You can nest loops inside comprehensions, but be careful —
# it can get confusing fast!

# --- Example 1: Flatten a list of lists ---
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flat = [num for row in matrix for num in row]
print(f"Flattened: {flat}")  # [1, 2, 3, 4, 5, 6, 7, 8, 9]

# This is equivalent to:
# flat = []
# for row in matrix:
#     for num in row:
#         flat.append(num)

# --- Example 2: All combinations ---
colors = ["red", "blue"]
sizes = ["S", "M", "L"]
combos = [f"{color}-{size}" for color in colors for size in sizes]
print(f"Combinations: {combos}")
# ['red-S', 'red-M', 'red-L', 'blue-S', 'blue-M', 'blue-L']

# --- Example 3: Create a multiplication table ---
table = [[i * j for j in range(1, 4)] for i in range(1, 4)]
print("Multiplication table:")
for row in table:
    print(f"  {row}")
# [1, 2, 3]
# [2, 4, 6]
# [3, 6, 9]

# WARNING: If a nested comprehension is hard to read, use regular
# loops instead! Readability is more important than cleverness.


# ============================================
# PART 7: When to Use vs Regular Loops
# ============================================

print("\n" + "=" * 50)
print("PART 7: When to use list comprehensions")
print("=" * 50)

# USE comprehensions when:
# 1. You're creating a new list by transforming/filtering another
# 2. The logic is simple (one line is clear)
# 3. You want cleaner, more "Pythonic" code

# Use REGULAR LOOPS when:
# 1. You need multiple steps or complex logic
# 2. You're not building a list (just doing actions)
# 3. Readability would suffer
# 4. You need to handle exceptions inside the loop

# --- GOOD use of comprehension ---
prices = [10.99, 24.50, 5.99, 49.99, 14.75]
discounted = [price * 0.9 for price in prices]  # 10% off
print(f"Discounted: {discounted}")

# --- BAD use of comprehension (too complex, use a loop!) ---
# Don't do this:
# result = [process(x) if x > 0 else handle(x) if x < 0 else skip(x) for x in data if valid(x)]
# That's unreadable! Use a regular loop instead.

# --- Side effects: use a regular loop ---
# DON'T use comprehension just for side effects:
# [print(x) for x in range(5)]    # BAD — creates useless list of Nones

# DO this instead:
for x in range(5):                  # GOOD — clear intent
    print(f"  Item {x}")


# ============================================
# PART 8: Practical Examples
# ============================================

print("\n" + "=" * 50)
print("PART 8: Practical examples")
print("=" * 50)

# --- Example 1: Extract emails from a list of user dicts ---
users = [
    {"name": "Alice", "email": "alice@example.com"},
    {"name": "Bob", "email": "bob@example.com"},
    {"name": "Charlie", "email": "charlie@example.com"},
]
emails = [user["email"] for user in users]
print(f"Emails: {emails}")

# --- Example 2: Find common elements ---
list_a = [1, 2, 3, 4, 5, 6]
list_b = [4, 5, 6, 7, 8, 9]
common = [x for x in list_a if x in list_b]
print(f"Common: {common}")         # [4, 5, 6]

# --- Example 3: Celsius to Fahrenheit ---
celsius = [0, 10, 20, 30, 40, 100]
fahrenheit = [(c * 9/5) + 32 for c in celsius]
print(f"Celsius:    {celsius}")
print(f"Fahrenheit: {fahrenheit}")

# --- Example 4: Word frequency prep ---
text = "the cat sat on the mat and the cat"
unique_words = list(set(text.split()))  # Get unique words
word_counts = [(word, text.split().count(word)) for word in unique_words]
print(f"Word counts: {word_counts}")


# ============================================
# --- KEY TAKEAWAYS ---
# ============================================
# 1. List comprehension: [EXPRESSION for ITEM in ITERABLE]
# 2. With filter: [EXPRESSION for ITEM in ITERABLE if CONDITION]
# 3. With if-else: [A if COND else B for ITEM in ITERABLE]
# 4. They replace the pattern: create empty list -> loop -> append
# 5. Nested comprehensions work but can hurt readability
# 6. Use for simple transformations and filtering
# 7. Use regular loops for complex logic or side effects
#
# The assembly line analogy:
# - ITERABLE    = raw materials entering the factory
# - if CONDITION = the quality inspector filtering items
# - EXPRESSION  = the machine transforming each item
# - [...]       = the box collecting finished products
# ============================================


# ============================================
# --- TRY IT YOURSELF ---
# ============================================
# Exercise 1: Given a list of numbers, create a list of only the
#             positive ones, squared. numbers = [-3, 1, -5, 4, -2, 7]
#
# Exercise 2: Given a sentence, create a list of words that have
#             more than 3 letters, all in uppercase.
#
# Exercise 3: Given a list of names, create a list of tuples:
#             (name, len(name)) for names starting with a vowel.
#
# Exercise 4: Flatten this: [[1,2],[3,4],[5,6]] into [1,2,3,4,5,6]
# ============================================
