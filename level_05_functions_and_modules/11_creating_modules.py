# ============================================
# Level 5 - Lesson 11: Creating Your Own Modules
# ============================================
# Real-life analogy: Imagine your kitchen getting cluttered. You have
# baking tools, cooking tools, cleaning supplies -- all in one drawer.
# The solution? Organize! Put baking stuff in one drawer, cooking tools
# in another, cleaning supplies under the sink.
#
# Creating modules is the same idea. Instead of putting ALL your code
# in one giant file, you split it into separate .py files. Each file
# handles one topic. Then you import from those files when you need them.
#
# What you'll learn:
# - Creating your own .py file as a module
# - Importing from your own files
# - The __init__.py file (brief intro to packages)
# - Organizing code across files
# ============================================


# --- THE CODE ---

# ---- Your first custom module ----
print("--- Creating your own module ---\n")

# A module is literally just a .py file. Let's say you create a file
# called "my_math_tools.py" with these contents:
#
# --- FILE: my_math_tools.py ---
# """My custom math tools module."""
#
# PI = 3.14159
#
# def circle_area(radius):
#     """Calculate the area of a circle."""
#     return PI * radius ** 2
#
# def circle_circumference(radius):
#     """Calculate the circumference of a circle."""
#     return 2 * PI * radius
#
# def rectangle_area(width, height):
#     """Calculate the area of a rectangle."""
#     return width * height
#
# def triangle_area(base, height):
#     """Calculate the area of a triangle."""
#     return 0.5 * base * height
# --- END OF FILE ---

# Then in another file, you'd import it:
#
#   import my_math_tools
#   area = my_math_tools.circle_area(5)
#   print(area)  # 78.53975
#
# Or:
#   from my_math_tools import circle_area, PI
#   area = circle_area(5)

print("To create a module:")
print("  1. Create a .py file (e.g., my_math_tools.py)")
print("  2. Write functions, variables, or classes in it")
print("  3. In another file, use 'import my_math_tools'")
print("  4. That's it! Any .py file is automatically a module.")


# ---- Let's actually create a module and use it ----
print("\n--- Live demo: creating and using a module ---\n")

# We'll create a small module right here by writing to a file,
# then importing from it. (Normally you'd just create the file
# in your editor.)

import os

# Create a temporary module file
module_code = '''"""
string_tools.py -- A module with handy string functions.
"""

def shout(text):
    """Convert text to uppercase with exclamation marks."""
    return f"!!! {text.upper()} !!!"

def whisper(text):
    """Convert text to lowercase with ellipsis."""
    return f"...{text.lower()}..."

def repeat(text, times=3):
    """Repeat text a given number of times, separated by spaces."""
    return " ".join([text] * times)

def title_case(text):
    """Convert text to title case (capitalize each word)."""
    return text.title()

def count_vowels(text):
    """Count the number of vowels in a string."""
    return sum(1 for char in text.lower() if char in "aeiou")

# A module-level variable
MODULE_VERSION = "1.0"
'''

# Write the module file
module_dir = os.path.dirname(os.path.abspath(__file__))
module_path = os.path.join(module_dir, "string_tools.py")

with open(module_path, "w") as f:
    f.write(module_code)

print(f"Created module: string_tools.py")
print(f"Location: {module_path}\n")

# Now import and use it!
import string_tools

print(f"Module version: {string_tools.MODULE_VERSION}")
print(f"shout('hello')       = {string_tools.shout('hello')}")
print(f"whisper('SECRET')    = {string_tools.whisper('SECRET')}")
print(f"repeat('ha', 5)      = {string_tools.repeat('ha', 5)}")
print(f"title_case('hi bob') = {string_tools.title_case('hi bob')}")
print(f"count_vowels('apple') = {string_tools.count_vowels('apple')}")

# You can also import specific functions:
from string_tools import shout, whisper

print(f"\nDirect import: {shout('wow')}")
print(f"Direct import: {whisper('be quiet')}")


# ---- What can a module contain? ----
print("\n--- What can a module contain? ---\n")

# A module can contain:
# 1. Functions       (most common)
# 2. Variables       (constants, configuration values)
# 3. Classes         (you'll learn about these later)
# 4. Other code      (runs when the module is first imported)

# Example of a module with mixed contents:
#
# --- FILE: game_config.py ---
# """Configuration for our game."""
#
# GAME_TITLE = "Space Adventure"
# MAX_PLAYERS = 4
# DEFAULT_LIVES = 3
# SCREEN_WIDTH = 800
# SCREEN_HEIGHT = 600
#
# def get_difficulty_settings(level):
#     difficulties = {
#         "easy":   {"speed": 1, "enemies": 3},
#         "medium": {"speed": 2, "enemies": 5},
#         "hard":   {"speed": 3, "enemies": 8},
#     }
#     return difficulties.get(level, difficulties["medium"])
# --- END OF FILE ---

print("A module can contain:")
print("  - Functions (the most common)")
print("  - Variables / constants")
print("  - Classes (you'll learn these later)")
print("  - Any Python code!")


# ---- Importing from your own files ----
print("\n--- Importing from your own files ---\n")

# When you write "import my_module", Python looks for my_module.py in:
# 1. The current directory (same folder as your script)
# 2. The directories in sys.path (Python's search path)
#
# Rule: If your module file is in the SAME FOLDER as your script,
# importing it "just works."

# Example project structure:
#
# my_project/
#     main.py            <-- your main script
#     helpers.py          <-- your helper module
#     math_tools.py       <-- your math module
#     data_handler.py     <-- your data module
#
# In main.py:
#     import helpers
#     import math_tools
#     from data_handler import load_data, save_data

print("Python looks for modules in the same folder first.")
print("If your files are together, importing 'just works'!")


# ---- Packages: folders of modules ----
print("\n--- Packages: organizing modules into folders ---\n")

# When you have LOTS of modules, you organize them into FOLDERS.
# A folder of modules is called a PACKAGE.

# To make a folder a package, add a special file: __init__.py

# Example project structure:
#
# my_project/
#     main.py
#     utils/                    <-- This is a PACKAGE (folder)
#         __init__.py           <-- Makes it a package (can be empty)
#         string_tools.py       <-- Module inside the package
#         math_tools.py         <-- Another module
#         file_tools.py         <-- Another module
#
# In main.py:
#     from utils import string_tools
#     from utils.math_tools import circle_area
#     import utils.file_tools as ft

print("A PACKAGE is a folder containing Python modules.")
print("It needs an __init__.py file (even if it's empty).")
print()
print("Structure:")
print("  my_project/")
print("      main.py")
print("      utils/                  <-- package")
print("          __init__.py         <-- marks it as a package")
print("          string_tools.py")
print("          math_tools.py")


# ---- The __init__.py file ----
print("\n--- The __init__.py file ---\n")

# __init__.py is a special file that:
# 1. Tells Python "this folder is a package"
# 2. Runs when the package is imported
# 3. Can be empty (just creating it is enough!)
# 4. Can contain initialization code

# Example __init__.py that makes importing easier:
#
# --- FILE: utils/__init__.py ---
# """Utils package -- handy utilities."""
#
# from utils.string_tools import shout, whisper
# from utils.math_tools import circle_area
#
# # Now users can do:
# # from utils import shout, circle_area
# # Instead of:
# # from utils.string_tools import shout
# --- END OF FILE ---

print("__init__.py can be empty -- its mere existence is enough.")
print("But you can also use it to make imports more convenient.")
print()
print("With __init__.py that re-exports:")
print("  from utils import shout           <-- clean!")
print()
print("Without it (still works, just longer):")
print("  from utils.string_tools import shout")


# ---- Real-world project structure ----
print("\n--- Real-world project structure ---\n")

# Here's how a real project might be organized:
#
# weather_app/
#     main.py              <-- Entry point: runs the app
#     config.py            <-- Settings and constants
#     api/
#         __init__.py
#         weather_api.py   <-- Fetches weather data
#         geocoding.py     <-- Converts city names to coordinates
#     display/
#         __init__.py
#         console.py       <-- Prints to terminal
#         charts.py        <-- Creates charts
#     utils/
#         __init__.py
#         helpers.py       <-- Misc helper functions
#         validators.py    <-- Input validation

print("Real projects split code by RESPONSIBILITY:")
print()
print("weather_app/")
print("    main.py              -- runs the app")
print("    config.py            -- settings")
print("    api/                 -- data fetching")
print("        __init__.py")
print("        weather_api.py")
print("        geocoding.py")
print("    display/             -- showing results")
print("        __init__.py")
print("        console.py")
print("        charts.py")
print("    utils/               -- helper tools")
print("        __init__.py")
print("        helpers.py")
print("        validators.py")


# ---- Best practices for modules ----
print("\n--- Best practices ---\n")

# 1. ONE TOPIC PER MODULE
#    Don't put everything in one file. If your file is 500+ lines,
#    consider splitting it up.

# 2. DESCRIPTIVE NAMES
#    Name modules by what they DO:
#    Good: math_tools.py, user_auth.py, email_sender.py
#    Bad:  stuff.py, utils2.py, misc.py

# 3. USE DOCSTRINGS
#    Put a docstring at the top of each module explaining what it's for.

# 4. KEEP IT CLEAN
#    Only put things in a module that belong together. A module about
#    email shouldn't also have functions for parsing JSON.

# 5. AVOID CIRCULAR IMPORTS
#    If module A imports from B, and B imports from A -- that's a
#    circular import and will cause problems. Reorganize to avoid this.

print("Best practices for modules:")
print("  1. One topic per module (keep it focused)")
print("  2. Use descriptive filenames (math_tools.py, not stuff.py)")
print("  3. Add a docstring at the top of each module")
print("  4. Only include related functionality")
print("  5. Avoid circular imports (A imports B, B imports A)")


# ---- Clean up our demo module ----
print("\n--- Cleaning up ---\n")

# Remove the module we created for the demo
if os.path.exists(module_path):
    os.remove(module_path)
    print(f"Cleaned up: removed {module_path}")


# --- WHAT JUST HAPPENED? ---
#
# You learned how to create and organize your own modules:
#
# Creating a module:
#   - Any .py file is a module
#   - Put functions, variables, and classes in it
#   - Import it from other files with "import my_module"
#
# Packages (folders of modules):
#   - A package is a folder with an __init__.py file
#   - __init__.py can be empty or contain initialization code
#   - Import with: from package import module
#
# The kitchen analogy:
#   - Module = a drawer with related tools
#   - Package = a cabinet with multiple drawers
#   - __init__.py = the label on the cabinet door


# --- KEY TAKEAWAYS ---
# 1. Any .py file is automatically a module.
# 2. Import your modules with "import filename" (without .py).
# 3. Your module must be in the same folder (or on Python's path).
# 4. A package is a folder of modules with an __init__.py file.
# 5. __init__.py can be empty -- it just marks the folder as a package.
# 6. Organize code by topic: one module per responsibility.
# 7. Use descriptive names for your modules.
# 8. Avoid circular imports (module A and B importing each other).


# --- TRY IT YOURSELF ---
# Challenge 1: Create a file called "greetings.py" with three functions:
#              say_hello(name), say_goodbye(name), say_thanks(name).
#              Then import and use them from another file.
#
# Challenge 2: Create a "converter.py" module with functions for:
#              km_to_miles, celsius_to_fahrenheit, kg_to_pounds.
#              Import and use each function.
#
# Challenge 3: Create a folder called "my_utils" with an __init__.py
#              file and two modules inside it. Try importing from
#              the package.
