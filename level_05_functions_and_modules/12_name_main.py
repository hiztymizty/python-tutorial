# ============================================
# Level 5 - Lesson 12: if __name__ == "__main__"
# ============================================
# Real-life analogy: Think of a bakery that has TWO modes:
#
# MODE 1 -- STORE MODE (imported):
#   When a restaurant orders bread from the bakery, they just want
#   the bread. They don't want to see the baker testing recipes,
#   tasting dough, or cleaning ovens. They just import the products.
#
# MODE 2 -- WORKSHOP MODE (run directly):
#   When the baker is working alone in the bakery, they DO test
#   recipes, taste dough, and experiment. This is the "main" mode
#   where the baker is in charge.
#
# `if __name__ == "__main__":` lets your Python file work in both
# modes. When run directly, it does everything. When imported by
# another file, it only provides its functions -- no testing code runs.
#
# What you'll learn:
# - What __name__ is
# - What "__main__" means
# - When a file is run directly vs imported
# - Why this pattern matters
# - Practical examples
# ============================================


# --- THE CODE ---

# ---- What is __name__? ----
print("--- What is __name__? ---\n")

# Every Python file has a special built-in variable called __name__.
# Its value changes depending on HOW the file is being used:
#
# If you RUN the file directly (python my_file.py):
#     __name__ is set to "__main__"
#
# If you IMPORT the file from another file:
#     __name__ is set to the module name (e.g., "my_file")

print(f"In THIS file, __name__ = '{__name__}'")
print()

# Since we're RUNNING this file directly, __name__ is "__main__".
# If another file did "import 12_name_main", __name__ would be
# "12_name_main" instead.


# ---- The basic pattern ----
print("--- The basic pattern ---\n")

# Here's the pattern you'll see in almost every Python project:

def greet(name):
    """Greet someone by name."""
    return f"Hello, {name}!"

def farewell(name):
    """Say goodbye to someone."""
    return f"Goodbye, {name}!"

# This code ONLY runs when the file is executed directly:
if __name__ == "__main__":
    print("This file was RUN DIRECTLY!")
    print(greet("Alice"))
    print(farewell("Bob"))

# If another file imports this one:
#   import 12_name_main
# The greet() and farewell() functions would be available,
# but the print statements above would NOT run.


# ---- Why does this matter? ----
print("\n--- Why does this matter? ---\n")

# Without the guard, importing a module runs ALL its code.
# Let's see the problem:

# Imagine this file WITHOUT the guard:
#
# --- FILE: calculator.py ---
# def add(a, b):
#     return a + b
#
# def multiply(a, b):
#     return a * b
#
# # Testing code (runs EVERY TIME the file is imported!)
# print("Testing calculator...")
# print(f"2 + 3 = {add(2, 3)}")
# print(f"4 * 5 = {multiply(4, 5)}")
# --- END OF FILE ---
#
# Now if someone does "import calculator" in their code, they'd see:
#   Testing calculator...
#   2 + 3 = 5
#   4 * 5 = 20
# They didn't ASK for that output! They just wanted the functions.

# WITH the guard:
#
# --- FILE: calculator.py (fixed) ---
# def add(a, b):
#     return a + b
#
# def multiply(a, b):
#     return a * b
#
# if __name__ == "__main__":
#     # This only runs when you do: python calculator.py
#     print("Testing calculator...")
#     print(f"2 + 3 = {add(2, 3)}")
#     print(f"4 * 5 = {multiply(4, 5)}")
# --- END OF FILE ---
#
# Now "import calculator" is clean -- no unwanted output!

print("Without the guard:")
print("  import calculator  -->  prints test output (unwanted!)")
print()
print("With the guard:")
print("  import calculator  -->  clean import, no output")
print("  python calculator.py -->  runs the test code")


# ---- Practical example: a utility module ----
print("\n--- Practical: a temperature converter module ---\n")

# This simulates what a well-structured module looks like:

def celsius_to_fahrenheit(celsius):
    """Convert Celsius to Fahrenheit."""
    return celsius * 9/5 + 32

def fahrenheit_to_celsius(fahrenheit):
    """Convert Fahrenheit to Celsius."""
    return (fahrenheit - 32) * 5/9

def celsius_to_kelvin(celsius):
    """Convert Celsius to Kelvin."""
    return celsius + 273.15

# The guard: only runs when this file is executed directly
if __name__ == "__main__":
    # Test our functions
    print("Temperature Converter - Test Mode")
    print("-" * 35)

    # Test Celsius to Fahrenheit
    test_temps = [0, 20, 37, 100]
    for c in test_temps:
        f = celsius_to_fahrenheit(c)
        print(f"  {c}C = {f:.1f}F")

    print()

    # Test Fahrenheit to Celsius
    test_temps_f = [32, 68, 98.6, 212]
    for f in test_temps_f:
        c = fahrenheit_to_celsius(f)
        print(f"  {f}F = {c:.1f}C")

    print()

    # Test Celsius to Kelvin
    print(f"  0C = {celsius_to_kelvin(0):.2f}K (absolute zero + 273.15)")
    print(f"  100C = {celsius_to_kelvin(100):.2f}K")


# ---- How to check __name__ value ----
print("\n--- Checking __name__ ---\n")

# You can always check what __name__ is:
print(f"Right now, __name__ = '{__name__}'")

if __name__ == "__main__":
    print("This means we're running the file directly.")
else:
    print("This means we were imported by another file.")


# ---- The pattern in detail ----
print("\n--- Breaking it down step by step ---\n")

# Step 1: Python starts running your file
# Step 2: It sets __name__ based on HOW the file was started
#   - Direct run (python my_file.py) --> __name__ = "__main__"
#   - Imported (import my_file)       --> __name__ = "my_file"
# Step 3: When it reaches "if __name__ == '__main__':", it checks
# Step 4: If True (direct run), it executes the block
# Step 5: If False (imported), it SKIPS the block

# DIAGRAM:
#
#   python my_file.py          import my_file
#         |                          |
#   __name__ = "__main__"      __name__ = "my_file"
#         |                          |
#   if __name__ == "__main__":  if __name__ == "__main__":
#        TRUE --> run block          FALSE --> skip block

print("When run directly:")
print("  __name__ = '__main__'  -->  guard block RUNS")
print()
print("When imported:")
print("  __name__ = 'my_file'   -->  guard block SKIPPED")


# ---- Common things to put in the guard ----
print("\n--- What goes inside the guard? ---\n")

# 1. TEST CODE -- testing your functions
# 2. DEMO CODE -- showing how to use the module
# 3. MAIN PROGRAM LOGIC -- when the file IS the main program
# 4. USER INTERACTION -- input(), print() for direct use

# Example: a module that can also run as a standalone tool

def word_count(text):
    """Count the number of words in a text."""
    return len(text.split())

def char_count(text):
    """Count the number of characters in a text."""
    return len(text)

def line_count(text):
    """Count the number of lines in a text."""
    return len(text.strip().split("\n"))

if __name__ == "__main__":
    # When run directly, it becomes a text analysis tool
    print("=== Text Analysis Tool ===\n")

    sample_text = """Python is a wonderful language.
It is easy to learn and fun to use.
Many people love Python for its simplicity.
The standard library makes it even more powerful."""

    print(f"Sample text:\n{sample_text}\n")
    print(f"Words:      {word_count(sample_text)}")
    print(f"Characters: {char_count(sample_text)}")
    print(f"Lines:      {line_count(sample_text)}")

    # If someone imports this module, they just get the functions:
    # from text_tools import word_count, char_count
    # count = word_count("hello world")  # 2


# ---- The bakery analogy revisited ----
print("\n--- The bakery analogy ---\n")

# Your Python file is a bakery:
#
# FUNCTIONS & VARIABLES = the products (bread, cakes, pastries)
#   - Always available, whether store is open or not
#   - Other files can "order" (import) them anytime
#
# if __name__ == "__main__": = the bakery's OWN kitchen activities
#   - Testing new recipes
#   - Tasting quality
#   - Experimenting
#   - Only happens when the baker is working directly (running the file)
#   - Customers (importing files) never see this

print("Bakery analogy:")
print("  Functions/variables = products (always available)")
print("  __main__ block      = kitchen testing (only when run directly)")
print()
print("  Restaurant imports bread --> gets bread, no kitchen mess")
print("  Baker works directly     --> tests recipes, tastes dough")


# ---- Real-world example: a script that's also a module ----
print("\n--- Real-world: dual-purpose file ---\n")

import math

def calculate_statistics(numbers):
    """Calculate basic statistics for a list of numbers."""
    if not numbers:
        return None

    n = len(numbers)
    mean = sum(numbers) / n
    sorted_nums = sorted(numbers)

    # Median
    if n % 2 == 0:
        median = (sorted_nums[n//2 - 1] + sorted_nums[n//2]) / 2
    else:
        median = sorted_nums[n//2]

    # Standard deviation
    variance = sum((x - mean) ** 2 for x in numbers) / n
    std_dev = math.sqrt(variance)

    return {
        "count": n,
        "mean": round(mean, 2),
        "median": median,
        "min": min(numbers),
        "max": max(numbers),
        "std_dev": round(std_dev, 2),
    }

if __name__ == "__main__":
    # Demo: run this file directly to see statistics in action
    print("=== Statistics Calculator Demo ===\n")

    test_data = [85, 92, 78, 95, 88, 72, 91, 83, 87, 79]
    print(f"Data: {test_data}\n")

    stats = calculate_statistics(test_data)
    for key, value in stats.items():
        print(f"  {key:<10}: {value}")

    print()
    print("When imported, just use: calculate_statistics(your_data)")


# --- WHAT JUST HAPPENED? ---
#
# We learned about the most important Python idiom:
#
#   if __name__ == "__main__":
#
# __name__ is a special variable that Python sets automatically:
#   - "__main__" when the file is run directly
#   - The module name when the file is imported
#
# The guard block (if __name__ == "__main__":) lets you write code
# that only runs when the file is executed directly -- not when
# it's imported by another file.
#
# The bakery analogy:
#   - Products (functions) = always available for import
#   - Kitchen testing (__main__ block) = only when run directly
#   - Customers (importing files) just get the products


# --- KEY TAKEAWAYS ---
# 1. __name__ is a built-in variable set by Python automatically.
# 2. When a file is run directly: __name__ == "__main__"
# 3. When a file is imported: __name__ == "module_name"
# 4. The guard "if __name__ == '__main__':" prevents code from
#    running when the file is imported.
# 5. Put test code, demos, and main program logic inside the guard.
# 6. Functions and variables OUTSIDE the guard are always available
#    for import.
# 7. This pattern is standard in Python -- use it in every module!
# 8. Think: bakery (store mode vs workshop mode).


# --- TRY IT YOURSELF ---
# Challenge 1: Create a file with two functions. Add a __main__
#              guard that tests both functions. Run it directly,
#              then import it from another file and verify the
#              test code doesn't run.
#
# Challenge 2: Add a __main__ guard to any previous lesson file
#              (like a challenge solution) that tests the functions.
#
# Challenge 3: Create a "mini tool" file that can be:
#              - Imported for its functions
#              - Run directly as a command-line tool using input()
