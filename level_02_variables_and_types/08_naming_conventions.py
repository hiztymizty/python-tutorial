# ============================================
# Level 2 - Lesson 8: Naming Conventions
# ============================================
# Real-life analogy: Naming variables is like LABELING
# BOXES in your garage.
#
# If you label a box "stuff" -- good luck finding anything!
# But if you label it "winter_clothes" or "kitchen_utensils",
# you'll know exactly what's inside without opening it.
#
# Good variable names are SELF-DOCUMENTING: anyone reading
# your code can understand what's going on without extra
# explanation. Bad names make code a mystery puzzle.
#
# What you'll learn:
# - snake_case for variables and functions
# - Why good names matter (self-documenting code)
# - Reserved words / keywords you can't use
# - Common naming patterns
# - Examples of good vs bad variable names
# ============================================


# --- THE CODE ---

# snake_case: the Python convention
print("--- snake_case ---")

# In Python, we use snake_case for variables and functions:
# - All lowercase letters
# - Words separated by underscores
# - No spaces, no hyphens, no camelCase

# Good snake_case examples:
user_name = "alice"
email_address = "alice@example.com"
total_price = 49.99
is_logged_in = True
number_of_items = 5
max_retry_count = 3

print("User:", user_name)
print("Email:", email_address)
print("Total:", total_price)

# Other naming styles (used in other contexts):
# camelCase: userName (used in JavaScript, Java -- NOT in Python variables)
# PascalCase: UserName (used for Python CLASS names -- you'll learn later)
# UPPER_SNAKE_CASE: MAX_SIZE (used for Python CONSTANTS -- values that never change)

# Constants (values that should NEVER change)
MAX_ATTEMPTS = 3
PI = 3.14159
TAX_RATE = 0.08
BASE_URL = "https://api.example.com"

print("\nConstants:")
print("Max attempts:", MAX_ATTEMPTS)
print("Tax rate:", TAX_RATE)

# Why good names matter
print("\n--- Good names vs bad names ---")

# BAD -- What does this code do? Nobody knows!
a = 15
b = 8.5
c = a * b
print("Bad names - result:", c)

# GOOD -- Crystal clear what's happening!
hourly_wage = 15
hours_worked = 8.5
total_pay = hourly_wage * hours_worked
print("Good names - total pay:", total_pay)

# Same calculation, but the good version reads like English!

# More examples of bad vs good:
print("\n--- More examples ---")

# BAD               ->  GOOD
# x = 25            ->  age = 25
# t = 98.6          ->  temperature_fahrenheit = 98.6
# n = "Alice"       ->  first_name = "Alice"
# lst = [1, 2, 3]   ->  test_scores = [1, 2, 3]
# flag = True       ->  is_active = True
# tmp = 100         ->  account_balance = 100
# val = "USD"       ->  currency_code = "USD"
# d = {}            ->  student_grades = {}

# Boolean naming -- use "is_", "has_", "can_", "should_" prefixes
is_active = True
has_permission = False
can_edit = True
should_retry = False

print("Is active:", is_active)
print("Has permission:", has_permission)
print("Can edit:", can_edit)
print("Should retry:", should_retry)

# Number naming -- be specific about WHAT the number represents
# BAD:
count = 5          # Count of what?
size = 100         # Size in what unit?
limit = 1000       # Limit on what?

# GOOD:
student_count = 5
file_size_mb = 100
daily_api_limit = 1000

# Reserved words / keywords you CAN'T use as variable names
print("\n--- Reserved keywords ---")
print("Python has words that are reserved for special purposes.")
print("You CANNOT use these as variable names:\n")

# Here are all Python keywords:
import keyword
print("Python keywords:")
for i, kw in enumerate(keyword.kwlist, 1):
    print(f"  {i:2d}. {kw}", end="")
    if i % 4 == 0:
        print()  # New line every 4 keywords
print()

# Common mistakes with keywords:
# class = "Math"     # ERROR! 'class' is a keyword
# return = 5         # ERROR! 'return' is a keyword
# for = "loop"       # ERROR! 'for' is a keyword
# True = "yes"       # ERROR! 'True' is a keyword

# Workarounds when you need a name that's a keyword:
class_ = "Math"      # Add an underscore at the end
type_ = "premium"    # This is a common Python convention
print(f"\nWorkaround: class_ = '{class_}', type_ = '{type_}'")

# Also avoid shadowing built-in functions!
# BAD -- these "shadow" (override) built-in Python functions:
# print = "hello"     # Now you can't use print() anymore!
# list = [1, 2, 3]    # Now you can't use list() anymore!
# type = "premium"    # Now you can't use type() anymore!
# input = "data"      # Now you can't use input() anymore!
# str = "text"        # Now you can't use str() anymore!
# int = 42            # Now you can't use int() anymore!

# GOOD alternatives:
print_message = "hello"
item_list = [1, 2, 3]
account_type = "premium"
user_input = "data"
name_str = "text"

# Common naming patterns
print("\n--- Common naming patterns ---")

# Loop counters: i, j, k are OK for simple loops
# (Everyone in programming understands these)
for i in range(3):
    print(f"  Loop iteration: {i}")

# Coordinates: x, y, z are fine for mathematical contexts
x = 10
y = 20

# Temporary values in very short scope: using descriptive mini-names
# For example, in a swap:
a, b = 1, 2
a, b = b, a  # Swapping -- 'a' and 'b' are clear enough here

# The golden rule: NAME LENGTH SHOULD MATCH SCOPE
# - Short scope (1-2 lines) -> short name is OK: i, x, n
# - Long scope (used throughout program) -> descriptive name: total_revenue
# - Global/constant -> very descriptive: MAXIMUM_LOGIN_ATTEMPTS

# Real-world example: good naming in action
print("\n--- Real-world example ---")
# A small program with GOOD names tells a story:

customer_name = "Alice Johnson"
item_name = "Wireless Headphones"
item_price = 79.99
tax_rate = 0.08
quantity = 2

subtotal = item_price * quantity
tax_amount = subtotal * tax_rate
total_with_tax = subtotal + tax_amount

print(f"Customer: {customer_name}")
print(f"Item: {item_name} x{quantity}")
print(f"Subtotal: ${subtotal:.2f}")
print(f"Tax ({tax_rate:.0%}): ${tax_amount:.2f}")
print(f"Total: ${total_with_tax:.2f}")

# Notice how you can READ the code like a story!
# You don't need comments to explain what each line does.
# The variable names DO the explaining.


# --- WHAT JUST HAPPENED? ---
#
# This lesson is different -- it's about STYLE, not syntax.
# Your code will work with bad names, but good names make your code:
#
# 1. READABLE: Other people (and future you) can understand it.
# 2. MAINTAINABLE: Easy to find and fix bugs.
# 3. PROFESSIONAL: This is how real-world Python code is written.
#
# snake_case is not just a suggestion -- it's the official Python
# style guide (PEP 8). All Python developers use it.
#
# Reserved keywords are special words Python uses for its own purposes
# (like 'if', 'for', 'while', 'class', 'return'). You can't use them
# as variable names because Python would get confused about whether
# you mean the keyword or your variable.
#
# Shadowing built-in functions (like naming a variable 'print' or 'list')
# doesn't cause an immediate error, but it "hides" the built-in function.
# After print = "hello", you can no longer use print() to display text!


# --- KEY TAKEAWAYS ---
# 1. Use snake_case for variables and functions: my_variable_name
# 2. Use UPPER_SNAKE_CASE for constants: MAX_RETRY_COUNT
# 3. Use descriptive names: total_price is better than tp or x.
# 4. Boolean variables should start with is_, has_, can_, should_.
# 5. Don't use Python keywords as variable names (if, for, class, etc.).
# 6. Don't shadow built-in functions (print, list, type, str, int, etc.).
# 7. Name length should match scope -- longer names for wider use.
# 8. Good names make your code self-documenting -- less need for comments.
# 9. Follow PEP 8 -- it's the official Python style guide.


# --- TRY IT YOURSELF ---
# Challenge 1: Take these badly named variables and rename them:
#              a = "John"
#              b = 25
#              c = "john@email.com"
#              d = True
#              e = 75000
#
# Challenge 2: Write a small program (5-10 lines) that calculates
#              something (tip, discount, BMI, etc.) using ONLY
#              well-named variables. Someone should be able to
#              understand your code without ANY comments.
#
# Challenge 3: List 5 Python keywords and explain what they do
#              (you'll learn them in upcoming levels!).
