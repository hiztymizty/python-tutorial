# ============================================
# Level 7 - Lesson 8: Generators
# ============================================
# Real-life analogy: A VENDING MACHINE THAT MAKES ITEMS ON DEMAND.
#
# A regular list is like buying 1,000 sandwiches at once and putting
# them ALL in your fridge. Your fridge (memory) fills up fast!
#
# A generator is like a vending machine: it makes ONE sandwich when
# you press the button, and it doesn't make the next one until you
# press again. You get sandwiches whenever you need them, but your
# fridge stays empty because items are made on demand.
#
# This is called "lazy evaluation" — values are produced only when
# you ask for them, not all at once.
#
# What you'll learn:
# - What generators are and why they exist
# - yield keyword vs return
# - Generator expressions: (x for x in range(10))
# - next() function — getting values one at a time
# - Why generators save memory
# ============================================


# ============================================
# PART 1: The Problem — Why Generators Exist
# ============================================

print("=" * 50)
print("PART 1: Why generators exist")
print("=" * 50)

import sys

# Imagine you need to process numbers from 1 to 1,000,000.

# --- The list approach (stores EVERYTHING in memory) ---
numbers_list = [x for x in range(1_000_000)]
list_size = sys.getsizeof(numbers_list)
print(f"List of 1M numbers: {list_size:,} bytes ({list_size // 1024} KB)")

# --- The generator approach (stores almost NOTHING) ---
numbers_gen = (x for x in range(1_000_000))
gen_size = sys.getsizeof(numbers_gen)
print(f"Generator of 1M numbers: {gen_size} bytes")

print(f"\nThe list uses {list_size // gen_size}x more memory!")

# --- WHAT JUST HAPPENED? ---
# The list created 1,000,000 numbers and stored them ALL in memory.
# The generator just REMEMBERS how to make them — it hasn't made any yet.
# Huge difference!


# ============================================
# PART 2: Your First Generator Function
# ============================================

print("\n" + "=" * 50)
print("PART 2: Your first generator function")
print("=" * 50)

# A generator function uses "yield" instead of "return".
# Each time you ask for a value, it runs until the next "yield",
# gives you that value, then PAUSES — waiting for you to ask again.

def count_up_to(n):
    """Generate numbers from 1 to n."""
    print("  (Generator starting...)")
    i = 1
    while i <= n:
        print(f"  (About to yield {i})")
        yield i                          # PAUSE and give this value
        print(f"  (Resumed after yielding {i})")
        i += 1
    print("  (Generator finished!)")

# Let's use it step by step:
print("Creating the generator:")
counter = count_up_to(3)
print(f"Type: {type(counter)}")   # <class 'generator'>
print("Generator created but NOT running yet!\n")

print("Asking for first value:")
val1 = next(counter)
print(f"Got: {val1}\n")           # 1

print("Asking for second value:")
val2 = next(counter)
print(f"Got: {val2}\n")           # 2

print("Asking for third value:")
val3 = next(counter)
print(f"Got: {val3}\n")           # 3

# --- WHAT JUST HAPPENED? ---
# 1. count_up_to(3) created the generator but didn't run ANY code
# 2. next(counter) ran until the first "yield" -> gave us 1, then PAUSED
# 3. next(counter) resumed, ran to next "yield" -> gave us 2, PAUSED
# 4. next(counter) resumed, ran to next "yield" -> gave us 3, PAUSED
#
# The function REMEMBERS where it left off between calls!


# ============================================
# PART 3: yield vs return
# ============================================

print("\n" + "=" * 50)
print("PART 3: yield vs return")
print("=" * 50)

# --- Regular function with return ---
def get_colors_list():
    """Returns ALL colors at once."""
    return ["red", "green", "blue"]

colors = get_colors_list()
print(f"Return: {colors}")        # ['red', 'green', 'blue']

# --- Generator function with yield ---
def get_colors_gen():
    """Yields colors one at a time."""
    yield "red"
    yield "green"
    yield "blue"

colors_gen = get_colors_gen()
print(f"Generator: {colors_gen}") # <generator object>

# To get the values, iterate:
for color in colors_gen:
    print(f"  Yielded: {color}")

# KEY DIFFERENCES:
# return: function runs to completion, gives back ALL data, function is DONE
# yield:  function PAUSES, gives back ONE value, resumes when asked

print("\n--- Return vs Yield summary ---")
print("return -> gives everything at once, function ends")
print("yield  -> gives one thing, pauses, can give more later")


# ============================================
# PART 4: Using Generators in for Loops
# ============================================

print("\n" + "=" * 50)
print("PART 4: Generators in for loops")
print("=" * 50)

# The most common way to use generators is in a for loop.
# The for loop calls next() automatically!

def fibonacci(limit):
    """Generate Fibonacci numbers up to a limit."""
    a, b = 0, 1
    while a <= limit:
        yield a
        a, b = b, a + b

print("Fibonacci numbers up to 100:")
for num in fibonacci(100):
    print(f"  {num}", end="")
print()

# --- Example: Generate even numbers ---
def even_numbers(start, stop):
    """Generate even numbers in a range."""
    current = start if start % 2 == 0 else start + 1
    while current <= stop:
        yield current
        current += 2

print("\nEven numbers from 1 to 20:")
for n in even_numbers(1, 20):
    print(f"  {n}", end="")
print()


# ============================================
# PART 5: Generator Expressions
# ============================================

print("\n" + "=" * 50)
print("PART 5: Generator expressions")
print("=" * 50)

# Just like list comprehensions, but with PARENTHESES instead of BRACKETS.
# List comprehension: [x ** 2 for x in range(10)]   -> builds a list
# Generator expression: (x ** 2 for x in range(10)) -> builds a generator

# --- List comprehension (all at once) ---
squares_list = [x ** 2 for x in range(10)]
print(f"List: {squares_list}")

# --- Generator expression (one at a time) ---
squares_gen = (x ** 2 for x in range(10))
print(f"Generator: {squares_gen}")

# Convert to list to see values:
print(f"As list: {list(squares_gen)}")

# --- Using in a for loop ---
print("\nSquares (from generator):")
for sq in (x ** 2 for x in range(6)):
    print(f"  {sq}", end="")
print()

# --- Using directly in functions ---
# Many functions accept generators directly!
total = sum(x ** 2 for x in range(10))    # No extra parentheses needed
print(f"\nSum of squares 0-9: {total}")    # 285

maximum = max(len(word) for word in ["hello", "world", "python"])
print(f"Longest word length: {maximum}")   # 6

# Check if any number is negative:
numbers = [3, 7, -1, 8, 2]
has_negative = any(n < 0 for n in numbers)
print(f"Has negative number: {has_negative}")  # True

# Check if all numbers are positive:
all_positive = all(n > 0 for n in numbers)
print(f"All positive: {all_positive}")         # False


# ============================================
# PART 6: Generators are ONE-TIME USE
# ============================================

print("\n" + "=" * 50)
print("PART 6: Generators are one-time use!")
print("=" * 50)

# IMPORTANT: Once a generator is exhausted, it's DONE.
# You can't "rewind" it!

gen = (x for x in [1, 2, 3])

print("First iteration:")
for val in gen:
    print(f"  {val}")

print("Second iteration (empty!):")
for val in gen:
    print(f"  {val}")    # Nothing prints!

print("(Generator was already exhausted)")

# If you need to iterate multiple times, either:
# 1. Create a new generator
# 2. Convert to a list first (if it fits in memory)


# ============================================
# PART 7: next() and StopIteration
# ============================================

print("\n" + "=" * 50)
print("PART 7: next() and StopIteration")
print("=" * 50)

# next() gets the next value. When there are no more values,
# it raises a StopIteration exception.

gen = (x for x in ["a", "b", "c"])

print(f"next: {next(gen)}")    # a
print(f"next: {next(gen)}")    # b
print(f"next: {next(gen)}")    # c

# next(gen) would raise StopIteration here!

# You can provide a DEFAULT value to avoid the error:
print(f"next with default: {next(gen, 'DONE')}")   # DONE (no error!)

# --- Practical use: get first matching item ---
numbers = [3, 7, 2, 8, 1, 5, 9]
first_even = next((n for n in numbers if n % 2 == 0), None)
print(f"\nFirst even number: {first_even}")  # 2

first_over_10 = next((n for n in numbers if n > 10), None)
print(f"First over 10: {first_over_10}")     # None


# ============================================
# PART 8: Practical Examples
# ============================================

print("\n" + "=" * 50)
print("PART 8: Practical examples")
print("=" * 50)

# --- Example 1: Read large files line by line ---
def read_lines(filename):
    """Generator that yields lines from a file one at a time."""
    try:
        with open(filename, "r") as f:
            for line in f:                 # Files are already generators!
                yield line.strip()
    except FileNotFoundError:
        print(f"File {filename} not found")

# --- Example 2: Infinite counter ---
def infinite_counter(start=0, step=1):
    """Generate numbers forever! (Use carefully)"""
    n = start
    while True:          # Infinite loop — but yield makes it safe
        yield n
        n += step

# Take only the first 10:
counter = infinite_counter(start=1, step=5)
first_10 = [next(counter) for _ in range(10)]
print(f"First 10 (step 5): {first_10}")
# [1, 6, 11, 16, 21, 26, 31, 36, 41, 46]

# --- Example 3: Pipeline of generators ---
def numbers_gen():
    """Generate some numbers."""
    yield from range(1, 21)    # yield from = yield each item

def doubled(gen):
    """Double each value from a generator."""
    for value in gen:
        yield value * 2

def only_divisible_by_3(gen):
    """Keep only values divisible by 3."""
    for value in gen:
        if value % 3 == 0:
            yield value

# Chain them together like a pipeline:
pipeline = only_divisible_by_3(doubled(numbers_gen()))
print(f"\nPipeline result: {list(pipeline)}")
# Numbers 1-20 -> doubled -> keep divisible by 3
# [6, 12, 18, 24, 30, 36]

# --- Example 4: Batch processor ---
def batches(data, batch_size):
    """Yield data in chunks of batch_size."""
    for i in range(0, len(data), batch_size):
        yield data[i:i + batch_size]

items = list(range(1, 18))   # [1, 2, ..., 17]
print("\nProcessing in batches of 5:")
for batch_num, batch in enumerate(batches(items, 5), 1):
    print(f"  Batch {batch_num}: {batch}")


# ============================================
# PART 9: Memory Comparison
# ============================================

print("\n" + "=" * 50)
print("PART 9: Memory savings")
print("=" * 50)

# Let's prove generators save memory:

# Find sum of squares of first 10 million numbers

# Using a list: would create 10M numbers in memory
# sum([x**2 for x in range(10_000_000)])   # DON'T run — uses ~800MB!

# Using a generator: uses almost no memory
# sum(x**2 for x in range(10_000_000))     # Uses ~120 bytes!

# Smaller demo:
import sys

sizes = [100, 1_000, 10_000, 100_000]
print(f"{'Count':<12} {'List Size':<15} {'Generator Size':<15}")
print("-" * 42)
for n in sizes:
    list_size = sys.getsizeof([x for x in range(n)])
    gen_size = sys.getsizeof(x for x in range(n))
    print(f"{n:<12,} {list_size:<15,} {gen_size:<15}")

print("\nGenerators always use the same tiny amount of memory!")


# ============================================
# --- KEY TAKEAWAYS ---
# ============================================
# 1. GENERATORS produce values ONE AT A TIME (lazy evaluation)
# 2. Use "yield" instead of "return" to create a generator function
# 3. Generator expressions: (expr for x in iterable) — like list comp
#    but with parentheses
# 4. next(gen) gets the next value; next(gen, default) avoids errors
# 5. Generators are ONE-TIME USE — once exhausted, they're empty
# 6. They save MASSIVE amounts of memory for large datasets
# 7. Perfect for: large files, infinite sequences, data pipelines
# 8. for loops call next() automatically
#
# The vending machine analogy:
# - List  = buying 1000 sandwiches at once (fills your fridge)
# - Generator = vending machine (makes one when you press the button)
# - yield = pressing the button (get one item, machine pauses)
# - next() = you pressing the button from the outside
# - StopIteration = the "SOLD OUT" sign
# ============================================


# ============================================
# --- TRY IT YOURSELF ---
# ============================================
# Exercise 1: Write a generator that yields powers of 2:
#             1, 2, 4, 8, 16, 32, ... (infinite)
#             Use next() to get the first 10 values.
#
# Exercise 2: Write a generator that yields only prime numbers.
#             Print the first 20 primes.
#
# Exercise 3: Write a generator that reads a file and yields only
#             lines that contain a specific keyword.
#
# Exercise 4: Compare memory usage: create a list of 1M strings
#             vs a generator of 1M strings. Print sizes.
# ============================================
