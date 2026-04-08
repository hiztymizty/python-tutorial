# ============================================
# Level 1 - Lesson 3: Running Python Scripts
# ============================================
# Real-life analogy: Writing code is like writing a recipe. But a
# recipe sitting in a drawer does nothing -- someone has to actually
# FOLLOW the steps. "Running" a Python script is like telling the
# computer: "Hey, follow these instructions NOW." There are a few
# different ways to do this, and we will learn all of them.
#
# What you'll learn:
# - What a Python script (file) is
# - How to run a script from the terminal
# - How to run a script from VS Code
# - What the Python interactive shell (REPL) is
# - The difference between scripts and the REPL
# ============================================


# --- THE CODE ---

print("Step 1: I am the first instruction.")
print("Step 2: I am the second instruction.")
print("Step 3: I am the third instruction.")
print()
print("Python ran all three steps in order, from top to bottom.")
print("That is how a script works!")
print()
print("------------------------------------")
print("  Fun fact: This file is a script!")
print("  A script is just a .py file with")
print("  Python instructions inside it.")
print("------------------------------------")
print()
print("You successfully ran a Python script. Well done!")
print()
print("Here is proof this file ran completely:")
print("The magic number is:", 7 * 6)


# --- WHAT JUST HAPPENED? ---
#
# When you ran this file, Python did the following:
#   1. Opened the file
#   2. Read line 1 -> printed "Step 1: I am the first instruction."
#   3. Read line 2 -> printed "Step 2: I am the second instruction."
#   4. Read line 3 -> printed "Step 3: I am the third instruction."
#   5. Read the empty print() -> printed a blank line
#   6. Kept going, line by line, until it reached the end
#   7. Finished and stopped
#
# That is it! A script runs from top to bottom, one line at a time.
#
# print("The magic number is:", 7 * 6)
#   - Here, Python does math! 7 * 6 = 42.
#   - The * symbol means multiplication in Python.
#   - Python calculates the answer and prints it alongside the text.
#   - Notice the comma: print can take multiple things separated by
#     commas, and it puts a space between them automatically.
#
#
# =============================================
# METHOD 1: RUNNING FROM THE TERMINAL
# =============================================
#
# The terminal (also called Command Prompt on Windows) is a text-based
# way to talk to your computer. Instead of clicking buttons, you type
# commands.
#
# Steps:
#   1. Open the terminal:
#      - Press Windows key, type "cmd", press Enter
#      - Or in VS Code: press Ctrl+` (backtick, the key above Tab)
#
#   2. Navigate to the folder containing this file:
#      - Type: cd D:\Programming\python\python_tutorial\level_01_hello_python
#      - "cd" means "change directory" (go to this folder)
#
#   3. Run the script:
#      - Type: python 03_running_scripts.py
#      - Press Enter
#
#   4. You should see the output appear!
#
# What happened:
#   - "python" tells the computer: "Use Python to..."
#   - "03_running_scripts.py" tells it: "...run this file."
#   - Together: "Use Python to run this file."
#
#
# =============================================
# METHOD 2: RUNNING FROM VS CODE
# =============================================
#
# This is the easiest way:
#
#   1. Open this file in VS Code
#   2. Click the play button (triangle icon) in the top-right corner
#      - Or right-click anywhere in the file and choose
#        "Run Python File in Terminal"
#   3. The output appears in the terminal panel at the bottom
#
# That is it! VS Code runs the "python filename.py" command for you
# behind the scenes. It is just a shortcut.
#
#
# =============================================
# METHOD 3: THE PYTHON INTERACTIVE SHELL (REPL)
# =============================================
#
# There is another way to run Python code: the interactive shell,
# also called the REPL (Read-Evaluate-Print Loop).
#
# To open it:
#   1. Open your terminal
#   2. Type: python
#   3. Press Enter
#   4. You should see something like:
#      Python 3.12.0 (...)
#      >>>
#
# The >>> is Python waiting for you to type a command. Try it:
#   >>> print("Hello from the REPL!")
#   Hello from the REPL!
#   >>> 2 + 2
#   4
#   >>> exit()
#
# To leave the REPL, type exit() and press Enter.
#
#
# SCRIPT vs. REPL -- What is the Difference?
#
# Think of it this way:
#   - A SCRIPT is like a letter. You write the whole thing, then
#     send it all at once. Python reads the entire file from top
#     to bottom.
#   - The REPL is like a conversation. You say one thing, Python
#     responds. You say another thing, Python responds. It is
#     back-and-forth, one line at a time.
#
# When to use which:
#   - Use SCRIPTS for real programs and projects (most of the time)
#   - Use the REPL for quick experiments and testing small ideas
#
# In this course, we will mostly use scripts (files like this one).


# --- KEY TAKEAWAYS ---
# 1. A Python script is a .py file containing Python instructions.
# 2. You can run a script from the terminal with: python filename.py
# 3. You can run a script from VS Code by clicking the play button.
# 4. The REPL (>>>) is an interactive mode for quick experiments.
# 5. Scripts run from top to bottom, one line at a time.
# 6. Python can do math: 7 * 6 gives you 42.


# --- TRY IT YOURSELF ---
# Challenge 1: Run this file using BOTH methods -- from the terminal
#              AND from VS Code. Make sure both work.
#
# Challenge 2: Open the Python REPL (type "python" in the terminal)
#              and try typing: print("I am in the REPL!")
#              Then type: 100 + 200
#              Then type: exit()
#
# Challenge 3: Add two more print() lines at the bottom of this
#              file. Run the file again. Do your new lines appear
#              at the end? Why?
