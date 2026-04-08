# ============================================
# Level 2 - Lesson 1: Variables
# ============================================
# Real-life analogy: Variables are like LABELED BOXES.
#
# Imagine you have a storage room full of boxes. Each box
# has a label on the outside (the variable name) and
# something stored inside (the value). You can look at
# what's inside, swap the contents, or put something
# completely new in the box.
#
# What you'll learn:
# - What variables are and why we need them
# - How to create variables with =
# - How to change variable values
# - Variable naming rules
# - The snake_case convention
# - Multiple assignment (a, b, c = 1, 2, 3)
# ============================================


# --- THE CODE ---

# Creating your first variables
name = "Alice"
age = 25
height = 5.6
is_student = True

# Let's see what's inside each box
print("--- Our first variables ---")
print(name)
print(age)
print(height)
print(is_student)

# Changing a variable's value (putting new stuff in the box)
print("\n--- Changing values ---")
age = 26
print("Happy Birthday! New age:", age)

name = "Bob"
print("New name:", name)

# Variable naming rules
first_name = "Charlie"        # Good: uses letters and underscores
last_name = "Brown"            # Good: descriptive snake_case
player_score_1 = 100           # Good: can include numbers (just not at the start)
_secret = "hidden"             # Good: can start with underscore

# These would cause errors (commented out so the program doesn't crash):
# 2nd_place = "Silver"         # BAD: can't start with a number
# my-name = "Dave"             # BAD: can't use hyphens (dashes)
# my name = "Dave"             # BAD: can't use spaces
# class = "Math"               # BAD: 'class' is a reserved Python keyword

# snake_case convention -- the Python way
print("\n--- snake_case examples ---")
user_name = "diana_prince"
email_address = "diana@example.com"
favorite_color = "blue"
number_of_pets = 3

print("User:", user_name)
print("Email:", email_address)
print("Color:", favorite_color)
print("Pets:", number_of_pets)

# Multiple assignment -- filling several boxes at once
print("\n--- Multiple assignment ---")
a, b, c = 1, 2, 3
print("a =", a)
print("b =", b)
print("c =", c)

# Same value in multiple boxes
x = y = z = 0
print("x =", x, "y =", y, "z =", z)

# Swapping two variables (a classic trick!)
print("\n--- Swapping variables ---")
left = "hello"
right = "world"
print("Before swap: left =", left, ", right =", right)

left, right = right, left  # Python makes this super easy!
print("After swap:  left =", left, ", right =", right)

# Variables can hold the result of calculations
print("\n--- Variables with calculations ---")
price = 19.99
quantity = 3
total = price * quantity
print("Total cost:", total)


# --- WHAT JUST HAPPENED? ---
#
# Line by line:
#
# name = "Alice"
#   - We created a box labeled 'name' and put the text "Alice" inside it.
#   - The = sign means "put this value into this variable" (it's NOT math equals!).
#   - Think of = as an arrow pointing left: name <-- "Alice"
#
# age = 25
#   - Created a box labeled 'age' and stored the number 25 in it.
#
# print(name)
#   - We opened the box labeled 'name' and showed what's inside.
#
# age = 26
#   - We opened the 'age' box, threw out the old value (25), and put 26 in.
#   - The old value is gone forever. Variables only hold ONE thing at a time.
#
# a, b, c = 1, 2, 3
#   - This is a shortcut! It creates three boxes at once.
#   - a gets 1, b gets 2, c gets 3.
#   - It's the same as writing: a = 1, then b = 2, then c = 3.
#
# left, right = right, left
#   - This swaps two variables in one line.
#   - Python reads the right side FIRST, then assigns to the left side.
#   - In many other programming languages, you'd need a temporary variable
#     to do this. Python makes it easy!
#
# total = price * quantity
#   - Python calculates price * quantity FIRST, then stores the result
#     in the 'total' box. The box holds the answer (59.97), not the formula.


# --- KEY TAKEAWAYS ---
# 1. Variables are labeled boxes that store values.
# 2. Use = to put a value into a variable (assignment).
# 3. You can change a variable's value at any time -- the old value is replaced.
# 4. Variable names can contain letters, numbers, and underscores.
# 5. Variable names CANNOT start with a number or contain spaces/hyphens.
# 6. Use snake_case for variable names in Python (words_separated_by_underscores).
# 7. You can assign multiple variables at once: a, b, c = 1, 2, 3
# 8. You can swap variables easily: a, b = b, a


# --- TRY IT YOURSELF ---
# Challenge 1: Create variables for your own name, age, and favorite food.
#              Print them all out.
#
# Challenge 2: Create two variables and swap their values. Print before and after.
#
# Challenge 3: Create variables for the price of 3 different items,
#              then calculate and print the total.
