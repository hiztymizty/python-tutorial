# ============================================
# Level 1 - Lesson 5: Comments
# ============================================
# Real-life analogy: Imagine you are writing a recipe. Between the
# steps, you add little sticky notes like "Mom's secret trick" or
# "Don't skip this step!" These notes are for YOU (or whoever reads
# the recipe), not for the person eating the food.
#
# Comments in Python are the same thing. They are notes for humans.
# Python completely ignores them. They exist only to help YOU (and
# other programmers) understand what the code does and why.
#
# What you'll learn:
# - What comments are and why they matter
# - Single-line comments with #
# - Multi-line comments with triple quotes
# - Best practices for writing good comments
# - What code looks like with and without comments
# ============================================


# --- THE CODE ---

# This is a single-line comment. Python ignores this entire line.

print("Hello!")  # This is an inline comment -- it comes after code

# You can use comments to explain what the next line does:
# Calculate the total price with tax
price = 100
tax_rate = 0.08
total = price + (price * tax_rate)
print("Total price:", total)

# You can use comments to leave yourself reminders:
# TODO: Add a discount feature later

# You can also "comment out" code to temporarily disable it:
# print("This line will NOT run because it is commented out")
print("This line WILL run because it is not commented out")

# --- Multi-line comments ---
"""
This is a multi-line comment (also called a docstring when used
in certain places). It starts and ends with three quotes.

You can write as many lines as you want in here.
Python will ignore all of this text.

Multi-line comments are great for:
- Explaining a big chunk of code
- Writing descriptions at the top of a file
- Temporarily disabling multiple lines of code
"""

print()
print("--- Code WITHOUT comments (hard to understand) ---")
print()

# --- Example: Code WITHOUT comments ---
x = 50
y = 30
z = x * y
w = z * 0.15
r = z - w
print(r)

print()
print("--- Code WITH comments (easy to understand!) ---")
print()

# --- Example: The SAME code WITH comments ---
# Calculate the final price after a 15% discount
original_price = 50           # Price of one item in dollars
quantity = 30                 # Number of items purchased
subtotal = original_price * quantity  # Total before discount
discount = subtotal * 0.15    # 15% discount amount
final_price = subtotal - discount     # Final price after discount
print(final_price)            # Display the result

# See the difference? The code does the EXACT same thing, but the
# version with comments is so much easier to understand!

print()
print("Both examples above print the same number.")
print("But the commented version is much clearer!")


# --- WHAT JUST HAPPENED? ---
#
# SINGLE-LINE COMMENTS
#   # This is a comment
#   - Any line that starts with # is a comment.
#   - Python skips it completely. It does not run it.
#   - You can also put a comment at the end of a line of code:
#     print("Hello")  # This prints hello
#
# MULTI-LINE COMMENTS
#   """
#   This is a multi-line comment.
#   It can span many lines.
#   """
#   - Start with three quotes (""") and end with three quotes.
#   - Everything between them is ignored by Python.
#   - You can use single quotes too: ''' like this '''
#
# COMMENTING OUT CODE
#   # print("I won't run")
#   - Adding # before a line of code stops it from running.
#   - This is called "commenting out" the code.
#   - It is useful when you want to temporarily disable a line
#     without deleting it.
#   - In VS Code, you can select lines and press Ctrl+/ to
#     comment or uncomment them quickly!
#
# WHY DO COMMENTS MATTER?
#   1. Future You: You might come back to your code in a month and
#      forget what it does. Comments remind you.
#   2. Other People: If someone else reads your code, comments help
#      them understand it.
#   3. Debugging: You can comment out lines to test which part of
#      your code is causing a problem.
#   4. Planning: You can write comments as a plan before writing
#      the actual code.


# --- KEY TAKEAWAYS ---
# 1. Comments are notes for humans. Python ignores them completely.
# 2. Single-line comments start with # (hash/pound sign).
# 3. Multi-line comments use triple quotes: """ ... """
# 4. Comments make code easier to understand and maintain.
# 5. You can "comment out" code to disable it temporarily.
# 6. Good comments explain WHY, not just WHAT.
#    - Bad:  # Set x to 5
#    - Good: # Starting lives for the player
# 7. VS Code shortcut: Ctrl+/ to toggle comments on selected lines.


# --- TRY IT YOURSELF ---
# Challenge 1: Write three lines of code (any print statements you
#              like). Add a comment above each one explaining what
#              it does.
#
# Challenge 2: Write a multi-line comment that describes yourself
#              (name, favorite food, a hobby).
#
# Challenge 3: Write a print() statement, then "comment it out" so
#              it does not run. Add a new print() below it that DOES
#              run. Verify that only the second one prints.
#
# Challenge 4: Take the "code without comments" example above
#              (the one with x, y, z, w, r) and add your OWN
#              comments to explain what each line does.
