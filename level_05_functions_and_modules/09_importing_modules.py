# ============================================
# Level 5 - Lesson 9: Importing Modules
# ============================================
# Real-life analogy: Imagine you're building a house. You don't
# make your own bricks, glass, and nails from scratch -- you go
# to different stores and IMPORT what you need:
#   - Bricks from the brick store (import bricks)
#   - Just the hammer from the tool store (from tools import hammer)
#   - The fancy paint store, but call it "FP" for short (import fancy_paint as fp)
#
# Python modules work the same way. Instead of writing everything
# yourself, you import ready-made code from modules -- files full
# of useful functions, variables, and tools.
#
# What you'll learn:
# - What modules are (files containing reusable Python code)
# - import module_name
# - from module import function
# - import module as alias
# - from module import * (and why to avoid it)
# ============================================


# --- THE CODE ---

# ---- What is a module? ----
print("--- What is a module? ---\n")

# A MODULE is simply a .py file containing Python code.
# That's it! Any .py file is a module.
#
# Python comes with HUNDREDS of built-in modules (the "standard library").
# You can also install third-party modules or create your own.
#
# Think of it like this:
#   - Your .py file  = your workshop
#   - A module       = a toolbox someone else made
#   - import         = bringing that toolbox into your workshop

print("A module is just a .py file with reusable code.")
print("Python has hundreds of built-in modules ready to use!\n")


# ---- Method 1: import module_name ----
print("--- Method 1: import module_name ---\n")

# This imports the ENTIRE module. You access its contents with
# the module name and a dot.

import math

# Now you can use anything from the math module:
print(f"math.pi       = {math.pi}")           # The constant pi
print(f"math.sqrt(16) = {math.sqrt(16)}")     # Square root
print(f"math.ceil(3.2) = {math.ceil(3.2)}")   # Round up
print(f"math.floor(3.8) = {math.floor(3.8)}") # Round down

# You MUST write "math." before each function/variable.
# It's like saying "Hey math toolbox, give me the sqrt tool."

# This is the SAFEST and most COMMON way to import.
# Why? Because it's crystal clear where each function comes from.


# ---- Method 2: from module import function ----
print("\n--- Method 2: from module import specific items ---\n")

# This imports SPECIFIC items from a module directly into your code.
# You can then use them WITHOUT the module name prefix.

from math import sqrt, pi, ceil

# Now you can use them directly (no "math." needed):
print(f"pi       = {pi}")
print(f"sqrt(25) = {sqrt(25)}")
print(f"ceil(4.1) = {ceil(4.1)}")

# You can import multiple things, separated by commas:
from random import randint, choice

random_number = randint(1, 100)
random_fruit = choice(["apple", "banana", "cherry"])
print(f"Random number: {random_number}")
print(f"Random fruit:  {random_fruit}")

# This is great when you only need a FEW things from a module.
# But be careful -- if you import "sqrt" from math, and later
# define your OWN function called "sqrt", they'll clash!


# ---- Method 3: import module as alias ----
print("\n--- Method 3: import module as alias ---\n")

# Sometimes module names are long. You can give them a SHORT NICKNAME.

import datetime as dt
import random as rnd

# Now use the short alias:
today = dt.date.today()
print(f"Today: {today}")

random_num = rnd.randint(1, 50)
print(f"Random (1-50): {random_num}")

# Common aliases you'll see in the real world:
# import numpy as np
# import pandas as pd
# import matplotlib.pyplot as plt
# import tensorflow as tf
#
# These are so common that everyone uses them. If you see "np" in
# someone's code, you KNOW it means numpy.

print()
print("Common aliases in Python world:")
print("  import datetime as dt")
print("  import numpy as np        (data science)")
print("  import pandas as pd       (data analysis)")


# ---- Method 4: from module import * (THE DANGEROUS ONE) ----
print("\n--- Method 4: from module import * (avoid this!) ---\n")

# This imports EVERYTHING from a module into your namespace:
# from math import *
#
# Now you could use: sqrt(16), pi, ceil(3.2), floor(3.8), etc.
# WITHOUT the "math." prefix.
#
# WHY IS THIS BAD?

# Problem 1: NAME COLLISIONS
# What if two modules both have a function called "log"?
# from math import *     # math has log()
# from logging import *  # logging also has log()
# log(10)  # Which log? Nobody knows! The last import wins.

# Problem 2: MYSTERY FUNCTIONS
# If you see "floor(3.7)" in your code, where did "floor" come from?
# With "math.floor(3.7)", it's obvious.

# Problem 3: CLUTTERED NAMESPACE
# from math import * dumps about 50 names into your code.
# Most of them you'll never use.

# The ONLY time it's acceptable:
# - Quick experiments in the Python shell
# - Very small scripts where clarity doesn't matter

# RULE: In real code, NEVER use "from module import *"

print("from module import * is tempting but dangerous!")
print("Problems:")
print("  1. Name collisions (two modules, same function name)")
print("  2. Mystery origins (where did this function come from?)")
print("  3. Namespace clutter (importing 50+ things you don't need)")
print()
print("ALWAYS prefer:")
print("  import math              (safest)")
print("  from math import sqrt    (when you need just a few things)")


# ---- Comparison of all methods ----
print("\n--- Comparison of all methods ---\n")

# Let's see the same operation with each import style:

# Style 1: import module
import math
result1 = math.sqrt(144)
print(f"import math          --> math.sqrt(144) = {result1}")

# Style 2: from module import item
from math import sqrt
result2 = sqrt(144)
print(f"from math import sqrt --> sqrt(144)      = {result2}")

# Style 3: import module as alias
import math as m
result3 = m.sqrt(144)
print(f"import math as m     --> m.sqrt(144)     = {result3}")

# Style 4: from module import * (don't do this in real code!)
# from math import *
# result4 = sqrt(144)

print()
print("Which to use?")
print("  - 'import module'           Most of the time (clear + safe)")
print("  - 'from module import func' When you use a few things often")
print("  - 'import module as alias'  When the module name is long")
print("  - 'from module import *'    Almost never!")


# ---- Where do imports go? ----
print("\n--- Where do imports go? ---\n")

# Convention: ALL imports go at the TOP of your file, before any
# other code. They're organized in this order:
#
# 1. Standard library imports (math, random, os, sys)
# 2. Third-party imports (numpy, requests, flask)
# 3. Your own module imports (my_utils, game_engine)
#
# Example:
# import os                     # Standard library
# import sys                    # Standard library
#
# import requests               # Third-party
# import numpy as np            # Third-party
#
# from my_project import utils  # Your own modules

# In THIS lesson file, we're putting imports in the middle to teach
# them step by step. In real code, move them all to the top!

print("Imports go at the TOP of your file.")
print("Order: standard library, then third-party, then your own.")


# ---- Practical example: using multiple imports ----
print("\n--- Practical: a simple program using imports ---\n")

import random
import math

# Generate random test scores and calculate statistics
scores = [random.randint(50, 100) for _ in range(10)]
print(f"Test scores: {scores}")

average = sum(scores) / len(scores)
print(f"Average:     {average:.1f}")
print(f"Rounded up:  {math.ceil(average)}")
print(f"Rounded down: {math.floor(average)}")
print(f"Square root of average: {math.sqrt(average):.2f}")

highest = max(scores)
lowest = min(scores)
print(f"Highest: {highest}")
print(f"Lowest:  {lowest}")
print(f"Range:   {highest - lowest}")


# ---- What happens when you import? ----
print("\n--- What happens when you import? ---\n")

# When Python hits "import math", it:
# 1. Searches for the module (checks built-in, then installed, then your files)
# 2. Runs the code in that module (just once, even if you import it again)
# 3. Creates a module object you can use
#
# Important: importing the same module twice doesn't run it twice.
# Python is smart -- it caches the module after the first import.

import math   # Already imported above -- Python just reuses it
import math   # Same -- no extra work done

print("Python only loads a module once, even if you import it multiple times.")
print("This is efficient -- no wasted work!")


# --- WHAT JUST HAPPENED? ---
#
# Modules are .py files containing reusable Python code.
# You bring their code into your file using "import".
#
# Four ways to import:
#   import math              Use as: math.sqrt(16)
#   from math import sqrt    Use as: sqrt(16)
#   import math as m         Use as: m.sqrt(16)
#   from math import *       Use as: sqrt(16)  -- AVOID THIS!
#
# The house-building analogy:
#   - Modules = specialty stores with pre-made supplies
#   - import = going to the store and bringing stuff to your workshop
#   - "math.sqrt" = "the sqrt tool from the math store"
#
# Best practices:
#   - Put all imports at the top of your file
#   - Prefer "import module" for clarity
#   - Use "from module import X" when you use X frequently
#   - Never use "from module import *" in real code


# --- KEY TAKEAWAYS ---
# 1. A module is a .py file containing reusable code.
# 2. "import math" -- imports the whole module, use as math.function().
# 3. "from math import sqrt" -- imports just sqrt, use directly.
# 4. "import math as m" -- gives the module a shorter alias.
# 5. "from math import *" -- imports everything, but DON'T do this!
# 6. Imports go at the TOP of your file.
# 7. Python only loads a module once, even with multiple import statements.
# 8. The standard library has hundreds of modules -- free tools!


# --- TRY IT YOURSELF ---
# Challenge 1: Import the "random" module and use it to:
#              - Generate a random number between 1 and 100
#              - Pick a random item from a list of colors
#              - Shuffle a list of numbers
#
# Challenge 2: Import ONLY "sqrt" and "pi" from math. Calculate
#              the circumference of a circle with radius 5
#              (formula: 2 * pi * radius).
#
# Challenge 3: Import the "datetime" module as "dt". Print today's
#              date and the current time.
