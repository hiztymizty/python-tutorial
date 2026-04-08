# ============================================
# Level 2 - Lesson 7: String Formatting
# ============================================
# Real-life analogy: String formatting is like FILL-IN-THE-BLANK
# templates.
#
# You know those Mad Libs books? "The ___ jumped over the ___."
# String formatting works the same way -- you create a template
# with blanks, and Python fills them in with your variables.
#
# What you'll learn:
# - f-strings (the modern, recommended way)
# - The .format() method
# - Old % style (mentioned, but not recommended)
# - Formatting numbers (decimal places, padding, commas)
# - Multi-line f-strings
# ============================================


# --- THE CODE ---

# Setup -- some variables to format
name = "Alice"
age = 30
price = 49.99
score = 0.856

# =============================================
# METHOD 1: f-strings (the BEST way -- use this!)
# =============================================
# f-strings were introduced in Python 3.6 and are the easiest to read.
# Just put an 'f' before the quote and use {curly braces} for variables.

print("--- f-strings (the modern way) ---")
print(f"Hello, my name is {name}.")
print(f"I am {age} years old.")
print(f"Next year I'll be {age + 1}.")   # You can put expressions inside {}!

# You can call functions and methods inside the curly braces
print(f"My name in uppercase: {name.upper()}")
print(f"Name length: {len(name)} characters")

# Formatting numbers with f-strings
print("\n--- Formatting numbers ---")

# Fixed decimal places
pi = 3.14159265
print(f"Pi: {pi}")              # 3.14159265 (all the decimals)
print(f"Pi: {pi:.2f}")          # 3.14 (2 decimal places)
print(f"Pi: {pi:.4f}")          # 3.1416 (4 decimal places, rounds!)

# Dollar amounts
total = 1234.5
print(f"Total: ${total:.2f}")   # $1234.50 (always 2 decimal places)

# Large numbers with commas
population = 8045311447
print(f"World population: {population:,}")           # 8,045,311,447
print(f"Exact price: ${total:,.2f}")                 # $1,234.50

# Percentages
print(f"Score: {score:.1%}")    # 85.6% (multiplies by 100 and adds %)
print(f"Score: {score:.0%}")    # 86% (0 decimal places)

# Padding and alignment
print("\n--- Padding and alignment ---")
for item, cost in [("Coffee", 4.99), ("Sandwich", 8.50), ("Cookie", 2.25)]:
    print(f"{item:<15} ${cost:>6.2f}")
#   Coffee           $ 4.99
#   Sandwich         $ 8.50
#   Cookie           $ 2.25
# <15 means "left-align in a space 15 characters wide"
# >6 means "right-align in a space 6 characters wide"

# Center alignment
title = "MENU"
print(f"\n{title:=^30}")   # =============MENU=============
# ^ means center, = is the fill character, 30 is the total width

# Padding numbers with zeros
order_number = 42
print(f"Order #{order_number:05d}")   # Order #00042 (pad with zeros, 5 digits)

# Multi-line f-strings
print("\n--- Multi-line f-strings ---")
name = "Bob"
age = 25
city = "New York"

profile = f"""
============================
  User Profile
============================
  Name:  {name}
  Age:   {age}
  City:  {city}
============================
"""
print(profile)

# =============================================
# METHOD 2: .format() method
# =============================================
# This was the main way before f-strings. You'll still see it in older code.

print("--- .format() method ---")
print("Hello, my name is {}.".format(name))
print("I am {} years old.".format(age))
print("{} is {} years old and lives in {}.".format(name, age, city))

# With numbered positions
print("{0} loves {1}. {0} eats {1} daily.".format("Alice", "chocolate"))
# The numbers refer to the position of the arguments (0 = first, 1 = second)

# With named placeholders
print("Name: {n}, Age: {a}".format(n="Charlie", a=35))

# Number formatting with .format()
print("Pi: {:.2f}".format(3.14159))
print("Population: {:,}".format(8000000000))

# =============================================
# METHOD 3: Old % style (just know it exists)
# =============================================
# This is the oldest way. You'll see it in legacy code.
# NOT recommended for new code -- use f-strings instead.

print("\n--- Old % style (not recommended) ---")
print("Hello, %s!" % name)           # %s = string
print("Age: %d" % age)               # %d = integer (digit)
print("Price: %.2f" % price)         # %.2f = float with 2 decimals
print("%s is %d years old." % (name, age))

# =============================================
# Comparison of all three methods
# =============================================
print("\n--- Comparison ---")
item_name = "Widget"
item_price = 29.99
item_qty = 3

# f-string (RECOMMENDED)
print(f"{item_qty}x {item_name} @ ${item_price:.2f} each")

# .format()
print("{}x {} @ ${:.2f} each".format(item_qty, item_name, item_price))

# % style
print("%dx %s @ $%.2f each" % (item_qty, item_name, item_price))

# All three print the same thing, but f-strings are the easiest to read!

# Practical example: a formatted receipt
print("\n--- Practical example: formatted receipt ---")
print(f"{'='*40}")
print(f"{'PYTHON CAFE':^40}")
print(f"{'='*40}")

items = [
    ("Espresso", 2, 3.50),
    ("Croissant", 1, 4.25),
    ("Orange Juice", 3, 2.99),
    ("Muffin", 2, 3.75),
]

print(f"{'Item':<20} {'Qty':>4} {'Price':>7} {'Total':>7}")
print(f"{'-'*40}")

grand_total = 0
for item_name, qty, unit_price in items:
    item_total = qty * unit_price
    grand_total += item_total
    print(f"{item_name:<20} {qty:>4} ${unit_price:>6.2f} ${item_total:>6.2f}")

print(f"{'-'*40}")
print(f"{'Grand Total:':<25} ${grand_total:>13.2f}")
print(f"{'='*40}")


# --- WHAT JUST HAPPENED? ---
#
# f"Hello, {name}"
#   - The 'f' before the quote makes it an f-string (formatted string literal).
#   - Anything inside {curly braces} is evaluated as Python code.
#   - {name} is replaced with the value of the 'name' variable.
#   - {age + 1} is replaced with the result of the calculation.
#
# f"{pi:.2f}"
#   - The part after the colon (:) is the FORMAT SPECIFICATION.
#   - .2f means "floating-point number with 2 decimal places."
#   - .2 = 2 decimal places, f = floating-point format.
#
# f"{population:,}"
#   - The comma after the colon adds thousand separators.
#   - 8000000000 becomes "8,000,000,000"
#
# f"{score:.1%}"
#   - The % format multiplies by 100 and adds a % sign.
#   - 0.856 becomes "85.6%"
#
# f"{item:<15}"
#   - < means left-align, 15 is the minimum width.
#   - If "Coffee" is 6 characters, it adds 9 spaces after it.
#
# f"{cost:>6.2f}"
#   - > means right-align, 6 is minimum width, .2f is 2 decimal places.
#
# f"{title:=^30}"
#   - = is the fill character, ^ means center-align, 30 is the width.
#
# "Hello, {}".format(name)
#   - {} is a placeholder. .format() fills it with the argument.
#   - Less readable than f-strings, but does the same job.
#
# "Hello, %s" % name
#   - %s is a placeholder for a string. Not recommended for new code.


# --- KEY TAKEAWAYS ---
# 1. USE F-STRINGS! They're the most readable and modern way.
# 2. f-strings: f"text {variable} text" -- put f before the quote.
# 3. Format numbers: {value:.2f} for 2 decimal places.
# 4. Add commas: {value:,} for thousand separators.
# 5. Percentages: {value:.1%} multiplies by 100 and adds %.
# 6. Alignment: < (left), > (right), ^ (center) with a width number.
# 7. .format() is the older way -- you'll see it, but prefer f-strings.
# 8. % formatting is the oldest way -- just know it exists.
# 9. Multi-line f-strings use triple quotes: f"""..."""


# --- TRY IT YOURSELF ---
# Challenge 1: Create variables for a product name, price, and quantity.
#              Print a nicely formatted line like: "3x Widget @ $9.99 = $29.97"
#
# Challenge 2: Format the number 1234567.891 with:
#              - Commas as thousand separators
#              - Exactly 2 decimal places
#              - Both commas AND 2 decimal places
#
# Challenge 3: Print a table of the first 5 squares (1^2 through 5^2)
#              with columns aligned neatly using f-string formatting.
