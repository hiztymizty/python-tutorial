# ============================================
# Level 7 - Lesson 10: map, filter, and reduce
# ============================================
# Real-life analogy: A FOOD PROCESSING FACTORY.
#
# Imagine a factory with three stations:
# - map()    = the PROCESSING station: every item gets transformed
#              (e.g., every potato gets peeled)
# - filter() = the QUALITY CONTROL station: only items that pass
#              inspection move forward (reject the rotten ones)
# - reduce() = the PACKAGING station: all items get combined into
#              one final product (potatoes become one bag of chips)
#
# What you'll learn:
# - map() — apply a function to every item
# - filter() — keep items that pass a test
# - reduce() — combine all items into one value
# - Using these with lambda functions
# - Comparison with list comprehensions
# ============================================


# ============================================
# PART 1: Quick Lambda Refresher
# ============================================

print("=" * 50)
print("PART 1: Quick lambda refresher")
print("=" * 50)

# Lambda = a tiny, anonymous (unnamed) function in one line.
# Syntax: lambda arguments: expression

# Regular function:
def double(x):
    return x * 2

# Same thing as a lambda:
double_lambda = lambda x: x * 2

print(f"Function: {double(5)}")          # 10
print(f"Lambda: {double_lambda(5)}")     # 10

# More examples:
add = lambda a, b: a + b
is_even = lambda n: n % 2 == 0
full_name = lambda first, last: f"{first} {last}"

print(f"add(3, 4) = {add(3, 4)}")
print(f"is_even(7) = {is_even(7)}")
print(f"full_name('Alice', 'Smith') = {full_name('Alice', 'Smith')}")

# Lambdas are most useful when passed to map(), filter(), etc.
# — situations where you need a quick function but don't want to
# define a whole named function.


# ============================================
# PART 2: map() — Transform Every Item
# ============================================

print("\n" + "=" * 50)
print("PART 2: map() — transform every item")
print("=" * 50)

# map(function, iterable) applies function to each item.
# It returns a MAP OBJECT (a lazy iterator — like a generator).

# Syntax: map(function, iterable)

# --- Example 1: Double every number ---
numbers = [1, 2, 3, 4, 5]

# Using a named function:
def double(x):
    return x * 2

doubled = list(map(double, numbers))
print(f"Doubled: {doubled}")            # [2, 4, 6, 8, 10]

# Using a lambda (shorter):
doubled_lambda = list(map(lambda x: x * 2, numbers))
print(f"Doubled (lambda): {doubled_lambda}")  # [2, 4, 6, 8, 10]

# --- WHAT JUST HAPPENED? ---
# map() took each number and applied the function to it:
# 1 -> double(1) -> 2
# 2 -> double(2) -> 4
# 3 -> double(3) -> 6
# ... and so on

# --- Example 2: Convert strings to integers ---
str_numbers = ["10", "20", "30", "40"]
int_numbers = list(map(int, str_numbers))
print(f"\nStrings to ints: {int_numbers}")  # [10, 20, 30, 40]

# --- Example 3: Get lengths of words ---
words = ["hello", "world", "python", "is", "great"]
lengths = list(map(len, words))
print(f"Lengths: {lengths}")              # [5, 5, 6, 2, 5]

# --- Example 4: Uppercase ---
names = ["alice", "bob", "charlie"]
upper = list(map(str.upper, names))
print(f"Uppercase: {upper}")             # ['ALICE', 'BOB', 'CHARLIE']

# --- Example 5: map() with multiple iterables ---
# If you give map() multiple iterables, the function receives
# one item from each:

list_a = [1, 2, 3]
list_b = [10, 20, 30]
sums = list(map(lambda a, b: a + b, list_a, list_b))
print(f"\nPairwise sums: {sums}")         # [11, 22, 33]

prices = [10.00, 25.50, 8.99]
quantities = [2, 1, 5]
totals = list(map(lambda p, q: round(p * q, 2), prices, quantities))
print(f"Order totals: {totals}")          # [20.0, 25.5, 44.95]


# ============================================
# PART 3: filter() — Keep Only What Passes
# ============================================

print("\n" + "=" * 50)
print("PART 3: filter() — keep items that pass")
print("=" * 50)

# filter(function, iterable) keeps items where function returns True.

# Syntax: filter(function, iterable)

# --- Example 1: Keep even numbers ---
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

evens = list(filter(lambda x: x % 2 == 0, numbers))
print(f"Even numbers: {evens}")           # [2, 4, 6, 8, 10]

# --- WHAT JUST HAPPENED? ---
# filter() tested each number:
# 1 -> is 1 % 2 == 0? No  -> rejected
# 2 -> is 2 % 2 == 0? Yes -> kept!
# 3 -> is 3 % 2 == 0? No  -> rejected
# ... and so on

# --- Example 2: Keep passing scores ---
scores = [45, 82, 91, 33, 75, 68, 99, 54]
passing = list(filter(lambda s: s >= 60, scores))
print(f"Passing scores: {passing}")       # [82, 91, 75, 68, 99]

# --- Example 3: Remove empty strings ---
data = ["Alice", "", "Bob", "", "", "Charlie", ""]
clean = list(filter(None, data))          # None = use truthiness
print(f"Clean data: {clean}")             # ['Alice', 'Bob', 'Charlie']

# Using filter(None, ...) is a neat trick:
# It keeps only "truthy" values (non-empty, non-zero, non-None)

# --- Example 4: Filter with named function ---
def is_long_word(word):
    return len(word) > 4

words = ["hi", "hello", "hey", "greetings", "yo", "welcome"]
long_words = list(filter(is_long_word, words))
print(f"Long words: {long_words}")        # ['hello', 'greetings', 'welcome']

# --- Example 5: Filter dictionary items ---
products = {"apple": 1.50, "steak": 12.99, "bread": 2.50, "caviar": 89.99}
expensive_keys = list(filter(lambda k: products[k] > 5.00, products))
print(f"Expensive items: {expensive_keys}")  # ['steak', 'caviar']


# ============================================
# PART 4: Combining map() and filter()
# ============================================

print("\n" + "=" * 50)
print("PART 4: Combining map and filter")
print("=" * 50)

# You can chain them! Filter first, then transform (or vice versa).

# --- Example: Get squares of even numbers ---
numbers = range(1, 11)

# Step 1: Filter to keep even numbers
# Step 2: Map to square them
even_squares = list(map(lambda x: x ** 2, filter(lambda x: x % 2 == 0, numbers)))
print(f"Even squares: {even_squares}")    # [4, 16, 36, 64, 100]

# That's a bit hard to read! Let's break it down:
evens = filter(lambda x: x % 2 == 0, numbers)   # Keep evens
squares = map(lambda x: x ** 2, evens)           # Square them
result = list(squares)                             # Convert to list
print(f"Step by step: {result}")

# --- Example: Process names ---
names = ["  alice  ", "BOB", "  charlie ", "", "Diana"]
# 1. Remove empty/whitespace-only names
# 2. Strip whitespace
# 3. Capitalize properly
processed = list(map(str.title, map(str.strip, filter(None, names))))
print(f"Processed names: {processed}")
# ['Alice', 'Bob', 'Charlie', 'Diana']


# ============================================
# PART 5: reduce() — Combine Into One
# ============================================

print("\n" + "=" * 50)
print("PART 5: reduce() — combine into one value")
print("=" * 50)

# reduce() takes all items and combines them into a SINGLE value.
# It's in the functools module (not a built-in).

from functools import reduce

# Syntax: reduce(function, iterable, initial_value)
# The function must take TWO arguments: accumulator and current item.

# --- Example 1: Sum of numbers ---
numbers = [1, 2, 3, 4, 5]
total = reduce(lambda acc, x: acc + x, numbers)
print(f"Sum: {total}")                    # 15

# How reduce works step by step:
# Step 1: acc=1,  x=2  -> 1 + 2  = 3
# Step 2: acc=3,  x=3  -> 3 + 3  = 6
# Step 3: acc=6,  x=4  -> 6 + 4  = 10
# Step 4: acc=10, x=5  -> 10 + 5 = 15
# Result: 15

# --- Example 2: Product of numbers ---
product = reduce(lambda acc, x: acc * x, numbers)
print(f"Product: {product}")              # 120 (1*2*3*4*5)

# --- Example 3: Find maximum ---
numbers = [34, 67, 12, 89, 23, 56]
maximum = reduce(lambda acc, x: acc if acc > x else x, numbers)
print(f"Maximum: {maximum}")              # 89

# --- Example 4: With initial value ---
# The third argument is the starting value for the accumulator.
numbers = [1, 2, 3]
total_plus_100 = reduce(lambda acc, x: acc + x, numbers, 100)
print(f"Sum + 100: {total_plus_100}")     # 106 (100 + 1 + 2 + 3)

# --- Example 5: Flatten a list of lists ---
nested = [[1, 2], [3, 4], [5, 6]]
flat = reduce(lambda acc, lst: acc + lst, nested, [])
print(f"Flattened: {flat}")               # [1, 2, 3, 4, 5, 6]

# --- Example 6: Build a sentence ---
words = ["Python", "is", "absolutely", "amazing"]
sentence = reduce(lambda acc, word: f"{acc} {word}", words)
print(f"Sentence: {sentence}")            # "Python is absolutely amazing"


# ============================================
# PART 6: Comparison with List Comprehensions
# ============================================

print("\n" + "=" * 50)
print("PART 6: map/filter vs list comprehensions")
print("=" * 50)

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# --- map vs comprehension ---
# map:
doubled_map = list(map(lambda x: x * 2, numbers))
# Comprehension:
doubled_comp = [x * 2 for x in numbers]
print(f"map:           {doubled_map}")
print(f"comprehension: {doubled_comp}")
print(f"Same? {doubled_map == doubled_comp}")

# --- filter vs comprehension ---
# filter:
evens_filter = list(filter(lambda x: x % 2 == 0, numbers))
# Comprehension:
evens_comp = [x for x in numbers if x % 2 == 0]
print(f"\nfilter:        {evens_filter}")
print(f"comprehension: {evens_comp}")
print(f"Same? {evens_filter == evens_comp}")

# --- Combined map + filter vs comprehension ---
# map + filter:
even_squares_mf = list(map(lambda x: x**2, filter(lambda x: x % 2 == 0, numbers)))
# Comprehension:
even_squares_comp = [x**2 for x in numbers if x % 2 == 0]
print(f"\nmap+filter:    {even_squares_mf}")
print(f"comprehension: {even_squares_comp}")

print("""
When to use which?:

  List comprehensions:
  + More readable for most cases
  + Can filter AND transform in one expression
  + More "Pythonic" (the community prefers them)

  map() / filter():
  + Cleaner when using existing named functions: map(int, strings)
  + Can be lazily evaluated (without wrapping in list())
  + Familiar if you come from other languages

  reduce():
  + Unique — no simple comprehension equivalent
  + Best for accumulation (sum, product, etc.)
  + But often sum(), max(), min() are clearer

  General rule: Use comprehensions for most things.
  Use map/filter when passing an existing function.
  Use reduce when you truly need to accumulate.
""")


# ============================================
# PART 7: Practical Examples
# ============================================

print("=" * 50)
print("PART 7: Practical examples")
print("=" * 50)

# --- Example 1: Process student data ---
students = [
    {"name": "Alice", "grade": 92},
    {"name": "Bob", "grade": 45},
    {"name": "Charlie", "grade": 78},
    {"name": "Diana", "grade": 55},
    {"name": "Eve", "grade": 88},
]

# Get names of passing students
passing_names = list(
    map(
        lambda s: s["name"],
        filter(lambda s: s["grade"] >= 60, students)
    )
)
print(f"Passing students: {passing_names}")
# ['Alice', 'Charlie', 'Eve']

# Average grade
avg = reduce(lambda acc, s: acc + s["grade"], students, 0) / len(students)
print(f"Average grade: {avg:.1f}")

# --- Example 2: Data cleaning pipeline ---
raw_data = ["  42 ", "hello", " 17", "abc", "99  ", "", "  7 "]

# Pipeline: strip -> filter valid numbers -> convert to int
stripped = map(str.strip, raw_data)
non_empty = filter(None, stripped)
valid_numbers = filter(str.isdigit, non_empty)
numbers = list(map(int, valid_numbers))
print(f"\nCleaned numbers: {numbers}")    # [42, 17, 99, 7]

# --- Example 3: Celsius to Fahrenheit ---
celsius = [0, 10, 20, 30, 40, 100]
fahrenheit = list(map(lambda c: round(c * 9/5 + 32, 1), celsius))
print(f"\nCelsius:    {celsius}")
print(f"Fahrenheit: {fahrenheit}")


# ============================================
# --- KEY TAKEAWAYS ---
# ============================================
# 1. map(func, iterable) transforms every item
# 2. filter(func, iterable) keeps items where func returns True
# 3. reduce(func, iterable) combines all items into one value
# 4. All three return lazy iterators (wrap in list() to see values)
# 5. Lambda functions are great for quick, one-line operations
# 6. List comprehensions are usually more readable in Python
# 7. Use map/filter when applying an existing named function
# 8. reduce is in functools — import it first
#
# The factory analogy:
# - map()    = processing station (transforms every item)
# - filter() = quality control (keeps only good items)
# - reduce() = packaging (combines everything into one product)
# ============================================


# ============================================
# --- TRY IT YOURSELF ---
# ============================================
# Exercise 1: Use map() to convert a list of temperatures from
#             Fahrenheit to Celsius. Formula: (F - 32) * 5/9
#
# Exercise 2: Use filter() to keep only palindrome words from a list.
#             (A palindrome reads the same forwards and backwards.)
#
# Exercise 3: Use reduce() to find the longest word in a list.
#
# Exercise 4: Use map() and filter() together to get the email
#             domains (part after @) of only gmail addresses from
#             a list of email strings.
# ============================================
