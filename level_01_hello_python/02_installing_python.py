# ============================================
# Level 1 - Lesson 2: Installing Python
# ============================================
# Real-life analogy: Before you can cook, you need a kitchen.
# Before you can paint, you need brushes and canvas. Before you
# can write Python code, you need to install two things:
#   1. Python itself (the language)
#   2. A code editor (the place where you write code)
# Think of Python as the language and VS Code as your notebook.
#
# What you'll learn:
# - How to install Python on Windows
# - How to check if Python is already installed
# - How to set up VS Code as your code editor
# - How to verify everything is working
# ============================================


# --- THE CODE ---

# This script checks if Python is working on your computer.
# If you can run this file and see the output below, you are
# all set!

import sys

print("=" * 50)
print("  Python Installation Check")
print("=" * 50)
print()
print("If you can see this message, Python is working!")
print()
print("Your Python version is:", sys.version)
print()
print("You are ready to start coding!")
print("=" * 50)


# --- WHAT JUST HAPPENED? ---
#
# import sys
#   - "import" is a command that brings in extra tools. Think of it
#     like opening a toolbox. "sys" is a toolbox that contains
#     information about your Python installation.
#   - Don't worry about import too much right now. We will cover it
#     in a later level. Just know it gives us access to more features.
#
# print("=" * 50)
#   - This prints the "=" character 50 times in a row.
#   - The * symbol here means "repeat." So "=" * 50 means
#     "repeat the = sign 50 times."
#   - This creates a nice visual divider line.
#
# sys.version
#   - This asks Python: "What version are you?"
#   - Python answers with its version number (like 3.12.0).
#
#
# =============================================
# STEP-BY-STEP: INSTALLING PYTHON ON WINDOWS
# =============================================
#
# STEP 1: Download Python
#   - Open your web browser
#   - Go to: https://www.python.org/downloads/
#   - Click the big yellow button that says "Download Python 3.x.x"
#     (the x's will be numbers -- that is the version number)
#
# STEP 2: Run the Installer
#   - Find the downloaded file (usually in your Downloads folder)
#   - Double-click it to run the installer
#   - *** IMPORTANT *** Check the box that says:
#     "Add Python to PATH"
#     This is at the bottom of the installer window. If you miss
#     this, Python won't work from the terminal! It is the #1
#     mistake beginners make.
#   - Click "Install Now"
#   - Wait for it to finish
#   - Click "Close"
#
# STEP 3: Verify the Installation
#   - Press the Windows key on your keyboard
#   - Type "cmd" and press Enter (this opens the Command Prompt)
#   - Type the following and press Enter:
#
#         python --version
#
#   - You should see something like: Python 3.12.0
#   - If you see a version number, Python is installed! Hooray!
#   - If you see an error, try:
#
#         python3 --version
#
#   - If neither works, go back to Step 2 and make sure you checked
#     "Add Python to PATH."
#
#
# =============================================
# STEP-BY-STEP: SETTING UP VS CODE
# =============================================
#
# VS Code (Visual Studio Code) is a free code editor made by
# Microsoft. It is where you will write your Python code. Think
# of it as Microsoft Word, but for code instead of essays.
#
# STEP 1: Download VS Code
#   - Go to: https://code.visualstudio.com/
#   - Click the big blue "Download" button
#   - Run the installer and follow the prompts
#   - Check "Add to PATH" if the option appears
#
# STEP 2: Install the Python Extension
#   - Open VS Code
#   - On the left sidebar, click the square icon (Extensions)
#     Or press Ctrl+Shift+X
#   - In the search bar, type "Python"
#   - Find the one by Microsoft (it should be the first result)
#   - Click "Install"
#
# STEP 3: Open This File in VS Code
#   - In VS Code, go to File > Open Folder
#   - Navigate to the folder containing this file
#   - Select it and click "Open"
#   - Click on this file in the left sidebar to open it
#
# STEP 4: Run This File
#   - With this file open, click the play button (triangle icon)
#     in the top-right corner of VS Code
#   - Or right-click in the file and choose "Run Python File"
#   - You should see the output in the terminal at the bottom!
#
#
# =============================================
# TROUBLESHOOTING COMMON ISSUES
# =============================================
#
# Problem: "python is not recognized as a command"
# Solution: Python was not added to PATH. Reinstall Python and
#           make sure to check "Add Python to PATH."
#
# Problem: VS Code says "No Python interpreter found"
# Solution: Press Ctrl+Shift+P, type "Python: Select Interpreter",
#           and choose the Python version you installed.
#
# Problem: The play button does not appear in VS Code
# Solution: Make sure the Python extension is installed (Step 2
#           in the VS Code section above).


# --- KEY TAKEAWAYS ---
# 1. You need two things: Python (the language) and VS Code (the
#    editor where you write code).
# 2. When installing Python, ALWAYS check "Add Python to PATH."
# 3. You can verify Python works by typing "python --version" in
#    the terminal.
# 4. The Python extension for VS Code gives you helpful features
#    like a play button to run your code.
# 5. "import" brings in extra tools -- we used "sys" to check our
#    Python version.


# --- TRY IT YOURSELF ---
# Challenge 1: Open your terminal (Command Prompt or the terminal
#              in VS Code) and type: python --version
#              Write down what version you have.
#
# Challenge 2: Run this file using the play button in VS Code.
#              What Python version does it report?
#
# Challenge 3: Try changing the print messages in this file to say
#              something different, then run it again.
