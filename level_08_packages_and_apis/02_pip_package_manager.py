# ============================================
# Level 8 - Lesson 2: pip -- Python's Package Manager
# ============================================
# Real-life analogy: pip is like an app store for Python.
# Want a tool to make web requests? Search for it, install it
# with one command, and start using it immediately. Want to
# remove it later? One command. Want to see everything you
# have installed? One command. Want to give a friend the exact
# same setup? Export your list, send it over, and they install
# everything in one go.
#
# What you'll learn:
# - What pip is and where it comes from
# - Installing packages: pip install
# - Uninstalling packages: pip uninstall
# - Listing installed packages: pip list
# - Freezing dependencies: pip freeze > requirements.txt
# - Installing from a file: pip install -r requirements.txt
# - Useful pip tips and tricks
# ============================================


# --- THE CODE ---
# NOTE: Like Lesson 1, this lesson focuses heavily on TERMINAL
# commands. The Python code below demonstrates concepts you can
# run, but the real pip commands happen in your terminal.

import subprocess
import sys


# ---- What is pip? ----
print("=" * 55)
print("What is pip?")
print("=" * 55)
print("""
pip stands for "pip installs packages" (yes, it's recursive!).

It is Python's official package manager. It comes bundled with
Python (version 3.4+), so you already have it.

pip connects to PyPI -- the Python Package Index -- which is a
giant online repository with over 400,000 packages that anyone
can download for free.

Think of it this way:
    PyPI = the app store       (where packages live online)
    pip  = the app installer   (downloads and installs them)
""")


# ---- Let's check our pip version ----
print("=" * 55)
print("Your pip Info")
print("=" * 55)

# We can run pip from inside Python like this:
result = subprocess.run(
    [sys.executable, "-m", "pip", "--version"],
    capture_output=True,
    text=True
)
print(f"pip version: {result.stdout.strip()}")
print()


# ---- The Essential pip Commands ----
print("=" * 55)
print("Essential pip Commands")
print("=" * 55)
print("""
1. INSTALL a package:
   pip install requests
   pip install flask
   pip install pandas

   Install a SPECIFIC version:
   pip install requests==2.31.0

   Install MINIMUM version:
   pip install requests>=2.25.0

2. UNINSTALL a package:
   pip uninstall requests
   (It will ask for confirmation. Use -y to skip.)
   pip uninstall requests -y

3. LIST installed packages:
   pip list

   This shows everything installed in your current
   environment, with version numbers.

4. SHOW info about a package:
   pip show requests

   Displays the version, author, location, dependencies,
   and more.

5. SEARCH for outdated packages:
   pip list --outdated

   Shows which of your packages have newer versions available.

6. UPGRADE a package:
   pip install --upgrade requests
   pip install -U requests          (shorthand)

   Downloads and installs the newest version.
""")


# ---- Let's see what we currently have installed ----
print("=" * 55)
print("Currently Installed Packages")
print("=" * 55)

result = subprocess.run(
    [sys.executable, "-m", "pip", "list", "--format=columns"],
    capture_output=True,
    text=True
)
# Show first 20 lines to keep output manageable
lines = result.stdout.strip().split("\n")
for line in lines[:20]:
    print(f"  {line}")
if len(lines) > 20:
    print(f"  ... and {len(lines) - 20} more packages")
print()


# ---- requirements.txt: The Shopping List ----
print("=" * 55)
print("requirements.txt -- The Shopping List")
print("=" * 55)
print("""
Imagine you set up a perfect kitchen for your project -- all
the right tools, all the right ingredients. Now your teammate
wants the exact same setup. Do you ship them your entire
kitchen? No! You give them a SHOPPING LIST.

That is what requirements.txt is: a text file listing every
package your project needs, with exact version numbers.

CREATING a requirements.txt:

    pip freeze > requirements.txt

    This takes a "snapshot" of everything installed and saves
    it to a file. The file looks like this:

        certifi==2023.7.22
        charset-normalizer==3.3.2
        idna==3.6
        requests==2.31.0
        urllib3==2.1.0

INSTALLING from a requirements.txt:

    pip install -r requirements.txt

    This reads the file and installs everything listed in it.
    Your teammate runs this one command and gets the exact same
    setup you have. Perfect reproducibility!

THE WORKFLOW:
    1. Create a virtual environment
    2. Install the packages you need
    3. pip freeze > requirements.txt
    4. Commit requirements.txt to git (but NOT the venv folder!)
    5. Your teammate clones the repo, creates their own venv,
       and runs: pip install -r requirements.txt
    6. Everyone has the same setup. No "works on my machine" problems!
""")


# ---- Let's create a requirements.txt demo ----
print("=" * 55)
print("Demo: What pip freeze Output Looks Like")
print("=" * 55)

result = subprocess.run(
    [sys.executable, "-m", "pip", "freeze"],
    capture_output=True,
    text=True
)
freeze_output = result.stdout.strip()
if freeze_output:
    lines = freeze_output.split("\n")
    print("pip freeze output (first 15 lines):")
    for line in lines[:15]:
        print(f"  {line}")
    if len(lines) > 15:
        print(f"  ... and {len(lines) - 15} more")
else:
    print("  (No packages installed beyond the defaults)")
print()


# ---- pip Tips and Tricks ----
print("=" * 55)
print("pip Tips and Tricks")
print("=" * 55)
print("""
1. ALWAYS use a virtual environment before pip install.
   Otherwise you are installing into your system Python,
   which can cause version conflicts between projects.

2. Use python -m pip instead of just pip.
   This makes sure you are using pip for the RIGHT Python:
       python -m pip install requests
   (Especially important if you have Python 2 and 3 installed.)

3. Install multiple packages at once:
       pip install requests flask pandas

4. Use pip install --upgrade pip to keep pip itself updated.

5. If pip install fails with a permissions error, you probably
   forgot to activate your virtual environment!

6. Common beginner mistake: running pip install in the wrong
   environment. Always check which environment is active:
       which python        (Mac/Linux)
       where python        (Windows)
""")


# ---- Popular packages worth knowing about ----
print("=" * 55)
print("Popular Packages Worth Knowing")
print("=" * 55)
print("""
Web:
    requests     - HTTP requests made easy
    flask        - Lightweight web framework
    django       - Full-featured web framework
    fastapi      - Modern async web framework

Data:
    pandas       - Data analysis and manipulation
    numpy        - Numerical computing
    matplotlib   - Data visualization (charts/graphs)

Automation:
    selenium     - Browser automation
    beautifulsoup4 - Web scraping (parsing HTML)
    schedule     - Job scheduling

Utilities:
    python-dotenv - Load environment variables from .env files
    pillow       - Image processing
    pytest       - Testing framework
    black        - Code formatter

You do NOT need to install all of these! Just install what
your project needs. That is the beauty of pip and venv.
""")


# --- WHAT JUST HAPPENED? ---
#
# 1. We learned that pip is Python's package manager, connecting
#    to PyPI (the Python Package Index) to install packages.
#
# 2. We covered the essential commands:
#    - pip install package_name     (install)
#    - pip uninstall package_name   (remove)
#    - pip list                     (see installed)
#    - pip show package_name        (details about one package)
#    - pip freeze > requirements.txt (save the list)
#    - pip install -r requirements.txt (install from the list)
#
# 3. We learned about requirements.txt -- the "shopping list" that
#    lets anyone recreate your exact environment.
#
# 4. We saw useful tips: always use a venv, use python -m pip,
#    and keep pip updated.
#
# The app store analogy:
#    PyPI = the app store catalog
#    pip install = downloading an app
#    pip uninstall = deleting an app
#    pip list = seeing what apps you have
#    pip freeze = making a list of your apps to share
#    requirements.txt = that list, saved as a file


# --- KEY TAKEAWAYS ---
# 1. pip is Python's package manager -- it installs packages from PyPI.
# 2. pip install package_name installs a package.
# 3. pip freeze > requirements.txt saves your dependencies to a file.
# 4. pip install -r requirements.txt installs everything from that file.
# 5. ALWAYS use a virtual environment before installing packages.
# 6. requirements.txt should be committed to git; the venv folder should NOT.


# --- TRY IT YOURSELF ---
# 1. Create a virtual environment (if you haven't already).
# 2. Activate it.
# 3. Run: pip list -- see what is installed (should be very little).
# 4. Run: pip install requests
# 5. Run: pip list again -- see the new package!
# 6. Run: pip show requests -- see its details.
# 7. Run: pip freeze > requirements.txt
# 8. Open the file and look at its contents.
# 9. Run: pip uninstall requests -y
# 10. Run: pip install -r requirements.txt -- it reinstalls everything!
