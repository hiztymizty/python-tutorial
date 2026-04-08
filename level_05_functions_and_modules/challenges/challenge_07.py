# ============================================
# Level 5 - Challenge 7: Docstrings
# ============================================
# Objective: Add proper docstrings to functions and access them.
# ============================================


# --- TASK 1: Add docstrings ---
# These functions work but have NO documentation. Add a proper
# docstring to each one. Include Parameters and Returns sections.

def celsius_to_fahrenheit(celsius):
    return celsius * 9/5 + 32

def find_longest(words):
    if not words:
        return ""
    return max(words, key=len)

def is_palindrome(text):
    cleaned = text.lower().replace(" ", "")
    return cleaned == cleaned[::-1]

def calculate_discount(price, discount_percent=10):
    discount = price * (discount_percent / 100)
    return price - discount

def count_words(sentence):
    if not sentence.strip():
        return 0
    return len(sentence.split())


# --- TASK 2: Access the docstrings ---
# After adding docstrings, print each one using .__doc__

# Your code here:
# print(celsius_to_fahrenheit.__doc__)


# --- TASK 3: Write a well-documented function ---
# Write a function called "analyze_text" that takes a string and
# returns a dictionary with: word_count, char_count, avg_word_length.
# Give it a thorough docstring with all sections.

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

print("=== Challenge 7 Solutions ===\n")

# TASK 1: Functions with docstrings

def celsius_to_fahrenheit(celsius):
    """
    Convert a temperature from Celsius to Fahrenheit.

    Parameters:
        celsius (float): Temperature in degrees Celsius.

    Returns:
        float: Temperature in degrees Fahrenheit.
    """
    return celsius * 9/5 + 32

def find_longest(words):
    """
    Find the longest word in a list of words.

    Parameters:
        words (list of str): A list of words to search through.

    Returns:
        str: The longest word. Returns empty string if the list is empty.
    """
    if not words:
        return ""
    return max(words, key=len)

def is_palindrome(text):
    """
    Check if a string is a palindrome (reads the same forwards and backwards).

    Ignores spaces and capitalization.

    Parameters:
        text (str): The text to check.

    Returns:
        bool: True if the text is a palindrome, False otherwise.
    """
    cleaned = text.lower().replace(" ", "")
    return cleaned == cleaned[::-1]

def calculate_discount(price, discount_percent=10):
    """
    Calculate the final price after applying a discount.

    Parameters:
        price (float): The original price in dollars.
        discount_percent (float): The discount percentage. Defaults to 10.

    Returns:
        float: The price after the discount is applied.
    """
    discount = price * (discount_percent / 100)
    return price - discount

def count_words(sentence):
    """
    Count the number of words in a sentence.

    Parameters:
        sentence (str): The sentence to count words in.

    Returns:
        int: The number of words. Returns 0 for empty/whitespace strings.
    """
    if not sentence.strip():
        return 0
    return len(sentence.split())


# TASK 2: Accessing docstrings
print("--- Task 2: Accessing docstrings ---\n")

functions = [celsius_to_fahrenheit, find_longest, is_palindrome,
             calculate_discount, count_words]

for func in functions:
    print(f"=== {func.__name__} ===")
    print(func.__doc__)
    print()


# TASK 3: Well-documented function
print("--- Task 3: analyze_text ---\n")

def analyze_text(text):
    """
    Analyze a text string and return word and character statistics.

    Takes a string of text and calculates the total number of words,
    total number of characters (excluding spaces), and the average
    word length.

    Parameters:
        text (str): The text to analyze. Can be any string.

    Returns:
        dict: A dictionary with three keys:
            - 'word_count' (int): Total number of words.
            - 'char_count' (int): Total characters (excluding spaces).
            - 'avg_word_length' (float): Average length of words,
              rounded to 2 decimal places. Returns 0 if text is empty.
    """
    words = text.split()
    word_count = len(words)
    char_count = len(text.replace(" ", ""))

    if word_count > 0:
        avg_length = round(char_count / word_count, 2)
    else:
        avg_length = 0

    return {
        "word_count": word_count,
        "char_count": char_count,
        "avg_word_length": avg_length,
    }

# Test it:
result = analyze_text("The quick brown fox jumps over the lazy dog")
print(f"Analysis: {result}")
print()
print("Docstring:")
print(analyze_text.__doc__)
