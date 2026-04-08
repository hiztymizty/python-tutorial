# ============================================
# Level 5 - Challenge 12: The __name__ == "__main__" Guard
# ============================================
# Objective: Add a proper __name__ guard to a script so it
# works both as a standalone tool and as an importable module.
# ============================================


# --- TASK 1: Fix this module ---
# The code below works fine when run directly, but when someone
# imports it, the test code runs and clutters their program.
# Add a __name__ guard to fix it.

# BROKEN VERSION (uncomment to see the problem):
# def add(a, b):
#     return a + b
#
# def subtract(a, b):
#     return a - b
#
# def multiply(a, b):
#     return a * b
#
# # This runs EVERY TIME someone imports this file:
# print("Testing calculator functions:")
# print(f"add(5, 3) = {add(5, 3)}")
# print(f"subtract(10, 4) = {subtract(10, 4)}")
# print(f"multiply(6, 7) = {multiply(6, 7)}")

# Your fixed version:


# --- TASK 2: Dual-purpose script ---
# Write a "word counter" that can be:
# a) Imported for its count_words() and count_chars() functions
# b) Run directly as a tool that analyzes a sample paragraph

# Your code here:


# --- TASK 3: Predict the output ---
# What prints when you RUN this file directly?
# What prints when you IMPORT this file from another file?
# Write your predictions as comments, then check.

# Your code here:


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

print("=== Challenge 12 Solutions ===\n")

# TASK 1: Fixed calculator module
print("--- Task 1: Fixed calculator module ---\n")

def add(a, b):
    """Add two numbers."""
    return a + b

def subtract(a, b):
    """Subtract b from a."""
    return a - b

def multiply(a, b):
    """Multiply two numbers."""
    return a * b

def divide(a, b):
    """Divide a by b. Returns None if b is zero."""
    if b == 0:
        return None
    return a / b

# The guard! Test code only runs when the file is executed directly.
if __name__ == "__main__":
    print("Calculator Module - Test Mode")
    print("-" * 30)
    print(f"add(5, 3)       = {add(5, 3)}")
    print(f"subtract(10, 4) = {subtract(10, 4)}")
    print(f"multiply(6, 7)  = {multiply(6, 7)}")
    print(f"divide(15, 4)   = {divide(15, 4)}")
    print(f"divide(10, 0)   = {divide(10, 0)}")
    print()
    print("When imported, only the functions are available.")
    print("This test output won't appear.")


# TASK 2: Dual-purpose word counter
print("\n--- Task 2: Dual-purpose word counter ---\n")

def count_words(text):
    """Count the number of words in a text string."""
    if not text.strip():
        return 0
    return len(text.split())

def count_chars(text, include_spaces=False):
    """Count characters in text. Optionally includes spaces."""
    if include_spaces:
        return len(text)
    return len(text.replace(" ", ""))

def count_sentences(text):
    """Count sentences (ending in . ! or ?)."""
    count = 0
    for char in text:
        if char in ".!?":
            count += 1
    return max(count, 1) if text.strip() else 0

def text_summary(text):
    """Print a complete summary of the text."""
    words = count_words(text)
    chars = count_chars(text)
    sentences = count_sentences(text)
    avg_word_len = chars / words if words > 0 else 0

    print(f"Words:          {words}")
    print(f"Characters:     {chars}")
    print(f"Sentences:      {sentences}")
    print(f"Avg word length: {avg_word_len:.1f}")

if __name__ == "__main__":
    # When run directly, analyze a sample paragraph
    sample = (
        "Python is a versatile programming language. "
        "It was created by Guido van Rossum in 1991. "
        "Python emphasizes code readability and simplicity! "
        "Many developers love it for its clean syntax. "
        "Is Python the best language? That depends on your needs."
    )

    print("=== Word Counter Tool ===")
    print()
    print(f"Text: {sample}")
    print()
    text_summary(sample)


# TASK 3: Predict the output
print("\n--- Task 3: Predictions ---\n")

GREETING = "Hello from the module!"

def get_greeting():
    """Return a greeting string."""
    return GREETING

if __name__ == "__main__":
    print("PREDICTION CHECK:")
    print(f"  __name__ = '{__name__}'")
    print()
    print("  When run directly:")
    print("    - __name__ is '__main__'")
    print("    - All the 'if __name__' blocks execute")
    print("    - You see test output and demos")
    print()
    print("  When imported:")
    print("    - __name__ would be 'challenge_12'")
    print("    - The 'if __name__' blocks are SKIPPED")
    print("    - Only functions/variables are available")
    print("    - No print output at all (except the solutions header)")
    print()
    print("  Available for import: add, subtract, multiply, divide,")
    print("  count_words, count_chars, count_sentences, text_summary,")
    print("  get_greeting, GREETING")
