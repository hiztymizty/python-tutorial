# ============================================
# Level 8 - Lesson 1: Virtual Environments
# ============================================
# Real-life analogy: Imagine you are a handyman who works on
# different projects -- building a deck, fixing plumbing, rewiring
# a house. Each project needs different tools. You would not dump
# ALL your tools into one giant pile, right? You would keep separate
# toolboxes: one for woodworking, one for plumbing, one for electrical.
#
# Virtual environments are separate toolboxes for your Python projects.
# Your web project needs Flask, your data project needs pandas, your
# game project needs pygame. They each get their OWN environment with
# their OWN packages, so they never interfere with each other.
#
# What you'll learn:
# - What virtual environments are and why they matter
# - How to create a virtual environment
# - How to activate and deactivate it
# - What the venv folder contains
# - Why you should ALWAYS use one for every project
# ============================================


# --- THE CODE ---
# NOTE: This lesson is mostly about TERMINAL COMMANDS, not Python code.
# The code below demonstrates concepts, but the real action happens
# in your terminal/command prompt. Follow along by reading the
# comments, then try the commands yourself!

import sys
import os

# Let's see where Python is currently installed on YOUR system:
print("=== Your Current Python Setup ===")
print(f"Python version:    {sys.version}")
print(f"Python executable: {sys.executable}")
print(f"Python path:       {sys.prefix}")
print()

# When you are NOT in a virtual environment, sys.prefix points to
# your system-wide Python installation. Every package you install
# goes into that one shared location.

# Check if we are inside a virtual environment right now:
in_venv = sys.prefix != sys.base_prefix
print(f"Are we in a virtual environment? {in_venv}")
print(f"  sys.prefix:      {sys.prefix}")
print(f"  sys.base_prefix: {sys.base_prefix}")
print()

# If both are the same, you are using the system Python.
# If they differ, you are inside a virtual environment!


# ---- THE PROBLEM: Why do we need virtual environments? ----
print("=" * 55)
print("THE PROBLEM: Why Virtual Environments?")
print("=" * 55)
print()
print("Imagine this scenario:")
print()
print("  Project A (your blog) needs requests version 2.25")
print("  Project B (your API)  needs requests version 2.31")
print()
print("  Without virtual environments, both projects share")
print("  the SAME Python installation. You can only have ONE")
print("  version of requests installed. So one project breaks!")
print()
print("  With virtual environments, each project gets its OWN")
print("  copy of Python and its OWN packages. Problem solved!")
print()


# ---- HOW TO CREATE A VIRTUAL ENVIRONMENT ----
print("=" * 55)
print("HOW TO: Create a Virtual Environment")
print("=" * 55)
print("""
Step 1: Open your terminal and navigate to your project folder.

    cd my_project

Step 2: Create the virtual environment.

    python -m venv myenv

    Breaking this down:
    - python         = run Python
    - -m venv        = use the built-in 'venv' module
    - myenv          = the name of the folder to create
                       (you can call it anything, but 'venv',
                       'myenv', or '.venv' are common names)

Step 3: Activate it!

    WINDOWS (Command Prompt):
        myenv\\Scripts\\activate

    WINDOWS (PowerShell):
        myenv\\Scripts\\Activate.ps1

    WINDOWS (Git Bash):
        source myenv/Scripts/activate

    MAC / LINUX:
        source myenv/bin/activate

    You will see the environment name appear in your prompt:
        (myenv) C:\\my_project>

    This tells you the environment is ACTIVE. Any packages you
    install now go into THIS environment only.

Step 4: Do your work! Install packages, run scripts, etc.

    pip install requests
    python my_script.py

Step 5: When you are done, deactivate it.

    deactivate

    Your prompt goes back to normal. You are back to the
    system Python.
""")


# ---- WHAT IS INSIDE THE VENV FOLDER? ----
print("=" * 55)
print("What is Inside the venv Folder?")
print("=" * 55)
print("""
When you run 'python -m venv myenv', it creates a folder
called 'myenv' with this structure:

    myenv/
    |-- Include/          (C header files, rarely used)
    |-- Lib/              (installed packages live here)
    |   |-- site-packages/
    |       |-- pip/
    |       |-- setuptools/
    |       |-- (your installed packages go here)
    |-- Scripts/          (on Windows) or bin/ (on Mac/Linux)
    |   |-- activate      (the activation script)
    |   |-- python.exe    (a copy/link to Python)
    |   |-- pip.exe       (pip for this environment)
    |-- pyvenv.cfg        (config file pointing to base Python)

The key thing: Lib/site-packages/ is where YOUR packages go.
When you 'pip install requests' inside this environment, it
lands in myenv/Lib/site-packages/requests/ -- NOT in your
system Python.
""")


# ---- IMPORTANT RULES ----
print("=" * 55)
print("IMPORTANT RULES")
print("=" * 55)
print("""
1. NEVER commit the venv folder to git.
   Add it to your .gitignore file:
       myenv/
       venv/
       .venv/

2. ALWAYS create a new venv for each project.
   This is standard professional practice.

3. Use requirements.txt to share dependencies.
   Instead of sharing your venv folder (which is huge),
   you share a small text file listing what to install.
   (We will cover this in the next lesson!)

4. The venv folder is disposable.
   You can delete it and recreate it anytime. The important
   thing is your requirements.txt file, not the venv itself.
""")


# ---- Let's see what packages are available right now ----
print("=" * 55)
print("Packages Available in Current Environment")
print("=" * 55)
print()

# This shows the directories where Python looks for packages:
print("Python searches for packages in these locations:")
for i, path in enumerate(sys.path[:5]):  # Show first 5
    print(f"  {i+1}. {path}")
if len(sys.path) > 5:
    print(f"  ... and {len(sys.path) - 5} more locations")


# --- WHAT JUST HAPPENED? ---
#
# 1. We learned that virtual environments are ISOLATED copies of
#    Python, each with their own set of installed packages.
#
# 2. We saw how to CREATE one with: python -m venv myenv
#
# 3. We saw how to ACTIVATE it:
#    - Windows: myenv\Scripts\activate
#    - Mac/Linux: source myenv/bin/activate
#
# 4. We saw how to DEACTIVATE it: just type 'deactivate'
#
# 5. We looked inside the venv folder and saw that it contains
#    its own Python executable and a site-packages directory for
#    installed packages.
#
# 6. We learned the golden rules:
#    - Never commit venv to git
#    - Always use one venv per project
#    - The venv is disposable; requirements.txt is what matters
#
# The toolbox analogy:
#    System Python = your garage with ALL your tools mixed together
#    Virtual env   = a labeled toolbox with ONLY the tools for one job
#    activate      = opening the toolbox and working from it
#    deactivate    = closing the toolbox and putting it away
#    requirements.txt = the list of tools inside (so someone else
#                       can buy the same ones)


# --- KEY TAKEAWAYS ---
# 1. Virtual environments isolate project dependencies so they
#    don't interfere with each other.
# 2. Create with: python -m venv myenv
# 3. Activate with: myenv\Scripts\activate (Windows) or
#    source myenv/bin/activate (Mac/Linux)
# 4. Deactivate with: deactivate
# 5. NEVER commit the venv folder to git -- use .gitignore.
# 6. Every new project should start with a fresh virtual environment.


# --- TRY IT YOURSELF ---
# 1. Open your terminal and create a new folder called "test_project".
# 2. Navigate into it and create a virtual environment called "venv".
# 3. Activate the environment -- notice how your prompt changes.
# 4. Run: python -c "import sys; print(sys.prefix)"
#    Does it point to your venv folder?
# 5. Run: pip list
#    You should see very few packages (just pip and setuptools).
# 6. Deactivate the environment.
# 7. Run pip list again -- notice the difference!
