# ============================================
# Level 5 - Lesson 1: What Are Functions?
# ============================================
# Real-life analogy: Think of a recipe in a cookbook. A recipe has a
# name ("Chocolate Cake"), ingredients you put in (flour, eggs, sugar),
# steps to follow, and a finished dish you get out. You write the
# recipe ONCE and you can bake that cake whenever you want -- no need
# to re-invent the recipe every time!
#
# Functions in Python work exactly the same way. You write the
# instructions once, give them a name, and then "call" that name
# whenever you need those instructions to run.
#
# What you'll learn:
# - Why functions exist (avoid repeating code, organize your program)
# - Built-in functions you already know
# - A preview of creating your own functions
# ============================================


# --- THE CODE ---

# ---- Why do functions exist? ----
# Problem: Imagine you need to greet 5 different people.
# WITHOUT functions, you'd repeat yourself:

print("=" * 40)
print("Hello! Welcome to our store!")
print("We hope you have a great time!")
print("=" * 40)

print()  # blank line

print("=" * 40)
print("Hello! Welcome to our store!")
print("We hope you have a great time!")
print("=" * 40)

print()

print("=" * 40)
print("Hello! Welcome to our store!")
print("We hope you have a great time!")
print("=" * 40)

# That's 15 lines for 3 greetings. Imagine doing this 100 times!
# What if you wanted to change the greeting? You'd have to change
# it in EVERY single copy. Yikes!

# WITH a function, you write it ONCE:
print("\n--- Now with a function ---\n")


def greet_customer():
    print("=" * 40)
    print("Hello! Welcome to our store!")
    print("We hope you have a great time!")
    print("=" * 40)


# And use it as many times as you want:
greet_customer()
print()
greet_customer()
print()
greet_customer()

# Same result, WAY less code. And if you want to change the greeting,
# you only change it in ONE place!


# ---- Built-in functions you already know ----
print("\n--- Built-in functions you already know ---\n")

# You've been using functions since Level 1 without even knowing it!

# print() -- displays text on screen
print("I'm a built-in function!")

# len() -- counts the length of something
my_list = [1, 2, 3, 4, 5]
print(f"Length of my_list: {len(my_list)}")

# type() -- tells you what type of data something is
print(f"Type of 42: {type(42)}")
print(f"Type of 'hello': {type('hello')}")

# input() -- gets text from the user (commented out so the file runs)
# name = input("What's your name? ")

# int(), float(), str() -- convert between types
number_as_string = "42"
number_as_int = int(number_as_string)
print(f"Converted '{number_as_string}' to {number_as_int} (type: {type(number_as_int).__name__})")

# range() -- creates a sequence of numbers
print(f"range(5) gives us: {list(range(5))}")

# max(), min(), sum() -- math on collections
scores = [85, 92, 78, 95, 88]
print(f"Scores: {scores}")
print(f"  Highest: {max(scores)}")
print(f"  Lowest:  {min(scores)}")
print(f"  Total:   {sum(scores)}")

# sorted() -- returns a sorted copy
print(f"  Sorted:  {sorted(scores)}")

# abs() -- absolute value
print(f"abs(-7) = {abs(-7)}")

# round() -- round a number
print(f"round(3.14159, 2) = {round(3.14159, 2)}")


# ---- Preview: your own function ----
print("\n--- Preview: creating your own function ---\n")


def add_two_numbers(a, b):
    """Add two numbers and return the result."""
    result = a + b
    return result


# Using our function:
answer = add_two_numbers(5, 3)
print(f"5 + 3 = {answer}")

answer2 = add_two_numbers(100, 200)
print(f"100 + 200 = {answer2}")

# Don't worry about the details yet -- we'll cover every piece
# in the upcoming lessons!


# --- WHAT JUST HAPPENED? ---
#
# 1. We saw the PROBLEM: repeating the same code over and over is
#    messy, error-prone, and hard to maintain.
#
# 2. We saw the SOLUTION: wrap that code in a function, give it a
#    name, and call it whenever needed.
#
# 3. We realized we've been using functions all along! print(), len(),
#    type(), int(), max(), sorted() -- these are all built-in functions
#    that Python provides for us.
#
# 4. We got a sneak peek at creating our own function with "def",
#    parameters (a, b), and "return".
#
# How a function works (the recipe analogy):
#
#   def make_cake(flour, eggs, sugar):   <-- Recipe name + ingredients
#       mix everything together           <-- Steps
#       bake at 350 degrees
#       return finished_cake              <-- The dish you get back
#
#   my_cake = make_cake(2_cups, 3, 1_cup)  <-- "Hey, make me a cake!"
#
# The key idea: DEFINE once, USE many times.


# --- KEY TAKEAWAYS ---
# 1. Functions let you write code ONCE and reuse it as many times as
#    you want.
# 2. Functions make your code organized, readable, and easier to fix.
# 3. You've been using built-in functions (print, len, type, etc.)
#    since the very beginning.
# 4. You can create your OWN functions (coming in the next lesson!).
# 5. A function is like a recipe: name, ingredients in, steps, dish out.


# --- TRY IT YOURSELF ---
# Challenge 1: Write the same message 3 times WITHOUT a function,
#              then rewrite it using a function. Feel the difference!
#
# Challenge 2: Use at least 5 different built-in functions on this
#              list: [10, 5, 8, 3, 12, 7]. Try len(), max(), min(),
#              sum(), sorted().
#
# Challenge 3: Can you figure out what the built-in function
#              isinstance(42, int) does? Try it with different
#              values and types!
