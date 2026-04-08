# ============================================
# Level 5 - Challenge 11: Create a Helper Module
# ============================================
# Objective: Create your own helper module and import from it.
#
# This challenge creates a helper module file, then imports
# and uses its functions -- demonstrating the full workflow.
# ============================================


# --- TASK 1: Create a helper module ---
# Create a file called "text_helpers.py" in the same directory
# with these functions:
#   - count_words(text): returns word count
#   - count_chars(text): returns character count (no spaces)
#   - reverse_words(text): returns text with words in reverse order
#   - title_case(text): returns text in title case
#   - censor_word(text, word): replaces a word with ****

# --- TASK 2: Import and use your module ---
# Import text_helpers and test each function.

# --- TASK 3: Create a second module ---
# Create "number_helpers.py" with:
#   - is_prime(n): checks if a number is prime
#   - factorial(n): calculates n!
#   - fibonacci(n): returns first n Fibonacci numbers
# Import and test these too.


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

import os

print("=== Challenge 11 Solutions ===\n")

# Get the directory of this script
script_dir = os.path.dirname(os.path.abspath(__file__))

# TASK 1: Create text_helpers.py
text_helpers_code = '''"""
text_helpers.py -- Handy functions for working with text.
"""


def count_words(text):
    """Count the number of words in a text string."""
    if not text.strip():
        return 0
    return len(text.split())


def count_chars(text):
    """Count characters in text, excluding spaces."""
    return len(text.replace(" ", ""))


def reverse_words(text):
    """Reverse the order of words in a string."""
    return " ".join(text.split()[::-1])


def title_case(text):
    """Convert text to title case (capitalize each word)."""
    return text.title()


def censor_word(text, word):
    """Replace all occurrences of a word with asterisks."""
    censored = "*" * len(word)
    return text.replace(word, censored)
'''

text_helpers_path = os.path.join(script_dir, "text_helpers.py")
with open(text_helpers_path, "w") as f:
    f.write(text_helpers_code)
print(f"Created: text_helpers.py")

# TASK 3: Create number_helpers.py
number_helpers_code = '''"""
number_helpers.py -- Handy functions for working with numbers.
"""


def is_prime(n):
    """Check if a number is prime."""
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def factorial(n):
    """Calculate the factorial of n (n!)."""
    if n < 0:
        return None
    if n <= 1:
        return 1
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def fibonacci(n):
    """Return the first n Fibonacci numbers as a list."""
    if n <= 0:
        return []
    if n == 1:
        return [0]

    fibs = [0, 1]
    for i in range(2, n):
        fibs.append(fibs[-1] + fibs[-2])
    return fibs
'''

number_helpers_path = os.path.join(script_dir, "number_helpers.py")
with open(number_helpers_path, "w") as f:
    f.write(number_helpers_code)
print(f"Created: number_helpers.py")

# TASK 2: Import and use text_helpers
import sys
sys.path.insert(0, script_dir)

import text_helpers
import number_helpers

print("\n--- Using text_helpers ---")
sample = "The quick brown fox jumps over the lazy dog"
print(f"Text: '{sample}'")
print(f"  count_words:   {text_helpers.count_words(sample)}")
print(f"  count_chars:   {text_helpers.count_chars(sample)}")
print(f"  reverse_words: {text_helpers.reverse_words(sample)}")
print(f"  title_case:    {text_helpers.title_case(sample)}")
print(f"  censor 'fox':  {text_helpers.censor_word(sample, 'fox')}")

print("\n--- Using number_helpers ---")
print(f"  is_prime(7):   {number_helpers.is_prime(7)}")
print(f"  is_prime(10):  {number_helpers.is_prime(10)}")
print(f"  factorial(6):  {number_helpers.factorial(6)}")
print(f"  factorial(10): {number_helpers.factorial(10)}")
print(f"  fibonacci(10): {number_helpers.fibonacci(10)}")

# Show primes up to 30
primes = [n for n in range(2, 31) if number_helpers.is_prime(n)]
print(f"  Primes up to 30: {primes}")

# Clean up the created module files
print("\n--- Cleaning up ---")
os.remove(text_helpers_path)
os.remove(number_helpers_path)
print("Removed helper module files (they were just for the demo).")
print("In a real project, you would keep them!")
