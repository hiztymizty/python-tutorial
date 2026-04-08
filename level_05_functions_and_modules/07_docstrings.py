# ============================================
# Level 5 - Lesson 7: Docstrings
# ============================================
# Real-life analogy: Imagine you buy a new appliance -- a blender,
# a microwave, or a drill. Inside the box there's always a little
# instruction sheet that tells you:
#   - What the thing does
#   - What parts/buttons it has
#   - What it produces (smoothie, warm food, a hole in the wall)
#
# Docstrings are the instruction sheet for your functions. They live
# right inside the function and tell anyone reading your code (including
# future-you!) what the function does, what it needs, and what it gives back.
#
# What you'll learn:
# - What docstrings are (documentation for your functions)
# - Triple-quote format
# - Describing what the function does, parameters, and return value
# - Accessing docstrings with help() and .__doc__
# - Why they matter
# ============================================


# --- THE CODE ---

# ---- What is a docstring? ----
print("--- What is a docstring? ---\n")

# A docstring is a special string that goes on the VERY FIRST LINE
# inside a function (or class, or module). It describes what the
# function does.

def greet(name):
    """Greet someone by name."""       # <-- This is a docstring!
    print(f"Hello, {name}!")

greet("Alice")

# That one-liner inside triple quotes is a docstring.
# It's not a comment (#), it's an actual string -- but Python treats
# it specially when it's the first thing in a function.

# Comments (#) are for the programmer reading the source code.
# Docstrings are for the programmer USING the function -- they can
# access docstrings at runtime without even looking at the source code!


# ---- Triple-quote format ----
print("\n--- Triple-quote format ---\n")

# Docstrings use triple quotes (""" or ''') so they can span
# multiple lines. Even one-line docstrings use triple quotes
# by convention.

# One-line docstring:
def square(n):
    """Return the square of a number."""
    return n * n

print(f"square(5) = {square(5)}")

# Multi-line docstring:
def calculate_bmi(weight_kg, height_m):
    """
    Calculate Body Mass Index (BMI).

    Takes a person's weight in kilograms and height in meters,
    then returns their BMI value.

    Parameters:
        weight_kg (float): Weight in kilograms.
        height_m (float): Height in meters.

    Returns:
        float: The calculated BMI value.
    """
    return weight_kg / (height_m ** 2)

bmi = calculate_bmi(70, 1.75)
print(f"BMI: {bmi:.1f}")

# Notice the structure of the multi-line docstring:
# Line 1: Brief summary of what the function does
# Line 2: Blank line
# Lines 3+: Detailed description, parameters, return value


# ---- Describing parameters and return values ----
print("\n--- Describing parameters and return values ---\n")

# There are several popular docstring styles. Here's a simple,
# beginner-friendly format:

def create_email(username, domain="gmail.com"):
    """
    Create an email address from a username and domain.

    Parameters:
        username (str): The user's name (before the @).
        domain (str): The email domain. Defaults to 'gmail.com'.

    Returns:
        str: A complete email address like 'alice@gmail.com'.
    """
    return f"{username}@{domain}"

email = create_email("alice")
print(f"Email: {email}")

email2 = create_email("bob", "yahoo.com")
print(f"Email: {email2}")

# Another example:
def find_longest_word(words):
    """
    Find the longest word in a list.

    Parameters:
        words (list): A list of strings.

    Returns:
        str: The longest word. If the list is empty, returns an
             empty string.
    """
    if not words:
        return ""
    return max(words, key=len)

result = find_longest_word(["cat", "elephant", "dog", "butterfly"])
print(f"Longest word: {result}")


# ---- Accessing docstrings with help() and .__doc__ ----
print("\n--- Accessing docstrings ---\n")

# Method 1: The .__doc__ attribute
# Every function stores its docstring in a special attribute called __doc__
print("--- Using .__doc__ ---")
print(f"greet.__doc__        = {greet.__doc__}")
print(f"square.__doc__       = {square.__doc__}")
print()

# For multi-line docstrings, __doc__ includes all the text:
print("--- Multi-line docstring via .__doc__ ---")
print(create_email.__doc__)

# Method 2: The help() function
# help() shows the docstring in a nicely formatted way.
# (Uncomment the line below to try it -- it opens an interactive viewer)
# help(create_email)

# Let's see help() output for a built-in function:
print("--- help() on built-in len ---")
help(len)

# When you type help(some_function) in Python, it reads the docstring
# and displays it. That's why docstrings matter -- they power the
# help system!


# ---- Docstrings for functions without return values ----
print("\n--- Docstrings for void functions ---\n")

def print_receipt(items, tax_rate=0.08):
    """
    Print a formatted receipt for a list of items.

    Parameters:
        items (list of tuple): Each tuple is (item_name, price).
        tax_rate (float): Tax rate as a decimal. Defaults to 0.08.

    Returns:
        None (prints the receipt directly).
    """
    subtotal = sum(price for _, price in items)
    tax = subtotal * tax_rate
    total = subtotal + tax

    print("  ----- RECEIPT -----")
    for item_name, price in items:
        print(f"  {item_name:<15} ${price:.2f}")
    print("  -------------------")
    print(f"  {'Subtotal':<15} ${subtotal:.2f}")
    print(f"  {'Tax':<15} ${tax:.2f}")
    print(f"  {'TOTAL':<15} ${total:.2f}")

my_items = [("Coffee", 4.50), ("Muffin", 3.25), ("Juice", 2.75)]
print_receipt(my_items)


# ---- Why docstrings matter ----
print("\n--- Why docstrings matter ---\n")

# 1. FUTURE YOU will forget what your function does.
#    A docstring is a gift to your future self.

# 2. OTHER PEOPLE can understand your function without reading the code.
#    They just call help(your_function).

# 3. TOOLS use docstrings. IDEs show them as tooltips when you hover.
#    Documentation generators turn them into web pages.

# 4. It makes your code PROFESSIONAL. Real-world Python code always
#    has docstrings.

# Think of it this way:
# - Code tells the computer WHAT to do.
# - Comments tell the programmer HOW the code works.
# - Docstrings tell the user WHAT THE FUNCTION does.


# ---- Good vs bad docstrings ----
print("--- Good vs bad docstrings ---\n")

# BAD docstrings:
def bad_example_1(x):
    """Function."""          # Too vague -- what does it do?
    return x * 2

def bad_example_2(data):
    """This function takes data and does stuff with it."""  # Not helpful!
    return sorted(data)

# GOOD docstrings:
def double(x):
    """Return double the input value."""  # Clear and specific!
    return x * 2

def sort_ascending(data):
    """
    Sort a list in ascending order.

    Parameters:
        data (list): The list to sort.

    Returns:
        list: A new sorted list (does not modify the original).
    """
    return sorted(data)

print(f"double(7)                   = {double(7)}")
print(f"sort_ascending([3, 1, 2])   = {sort_ascending([3, 1, 2])}")

# Rules of thumb for good docstrings:
# - Start with a verb: "Return...", "Calculate...", "Print...", "Check..."
# - Be specific: mention types and what values mean
# - Mention defaults for optional parameters
# - Mention edge cases (what happens with empty input?)


# ---- Module docstrings ----
print("\n--- Module docstrings ---\n")

# You can also put a docstring at the very TOP of a .py file (before
# any code). That becomes the module's docstring.

# Example (what it would look like at the top of a file):
# """
# my_math_tools.py
#
# A collection of handy math functions for everyday calculations.
# Includes functions for area, volume, and unit conversions.
# """

# We won't demonstrate this live (since our docstring is already this
# lesson's header), but know that modules can have docstrings too!

print("Module docstrings go at the very top of a .py file.")
print("They describe what the entire file/module is about.")


# ---- Putting it all together ----
print("\n--- Complete example ---\n")

def calculate_tip(bill_amount, service_quality="good"):
    """
    Calculate a restaurant tip based on bill amount and service quality.

    Tip percentages:
        - 'excellent': 25%
        - 'good':      20% (default)
        - 'okay':      15%
        - 'poor':      10%

    Parameters:
        bill_amount (float): The total bill in dollars.
        service_quality (str): How the service was. Must be one of
            'excellent', 'good', 'okay', or 'poor'. Defaults to 'good'.

    Returns:
        float: The tip amount in dollars.

    Raises:
        ValueError: If service_quality is not a recognized level.
    """
    tip_rates = {
        "excellent": 0.25,
        "good": 0.20,
        "okay": 0.15,
        "poor": 0.10,
    }

    if service_quality not in tip_rates:
        raise ValueError(
            f"Unknown service quality: '{service_quality}'. "
            f"Choose from: {list(tip_rates.keys())}"
        )

    return bill_amount * tip_rates[service_quality]

# Using the function:
bill = 85.00
tip = calculate_tip(bill, "excellent")
print(f"Bill: ${bill:.2f}")
print(f"Tip (excellent service): ${tip:.2f}")
print(f"Total: ${bill + tip:.2f}")

print()

# Reading its docstring:
print("Docstring for calculate_tip:")
print(calculate_tip.__doc__)


# --- WHAT JUST HAPPENED? ---
#
# Docstrings are special strings placed as the FIRST statement inside
# a function. They serve as built-in documentation.
#
# Format:
#   def my_func():
#       """One-line summary."""       <-- single-line docstring
#
#   def my_func():
#       """                           <-- multi-line docstring
#       Summary line.
#
#       Parameters:
#           param1 (type): Description.
#
#       Returns:
#           type: Description.
#       """
#
# Accessing docstrings:
#   my_func.__doc__    --> returns the raw docstring text
#   help(my_func)      --> shows a formatted version
#
# Why they matter:
#   - They help you and others understand your code
#   - IDEs use them for tooltips and autocomplete
#   - The help() system reads them
#   - They make your code professional and maintainable


# --- KEY TAKEAWAYS ---
# 1. A docstring is a triple-quoted string on the first line of a function.
# 2. It describes WHAT the function does, not HOW it does it.
# 3. Multi-line docstrings should list parameters, return values,
#    and any special behavior.
# 4. Access docstrings with .__doc__ or help().
# 5. Good docstrings start with a verb and are specific.
# 6. Modules (entire .py files) can have docstrings too.
# 7. Think of docstrings as the instruction manual that comes
#    with your function "appliance."


# --- TRY IT YOURSELF ---
# Challenge 1: Write a function called "is_even" that checks if a number
#              is even. Give it a proper docstring with Parameters and
#              Returns sections.
#
# Challenge 2: Write a function with a docstring, then print its
#              docstring using .__doc__. Try calling help() on it too.
#
# Challenge 3: Look at the docstrings of built-in functions:
#              print(abs.__doc__)
#              print(sorted.__doc__)
#              What do you notice about their format?
