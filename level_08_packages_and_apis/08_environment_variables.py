# ============================================
# Level 8 - Lesson 8: Environment Variables
# ============================================
# Real-life analogy: Imagine you have a LOCKED SAFE in your
# office. Inside the safe, you keep sensitive documents: bank
# account numbers, passwords, secret codes. You don't pin these
# on the office bulletin board for everyone to see!
#
# Environment variables work the same way. They store sensitive
# information (API keys, passwords, database URLs) OUTSIDE your
# code, so you never accidentally share them when you share your
# code with others.
#
# What you'll learn:
# - What environment variables are
# - Why you should use them (security!)
# - Accessing them with os.environ
# - Using .env files with python-dotenv
# - The .gitignore file (NEVER commit .env!)
# ============================================


# --- THE CODE ---

import os


# ---- Step 1: What Are Environment Variables? ----
print("=" * 55)
print("1. What Are Environment Variables?")
print("=" * 55)
print("""
Environment variables are KEY=VALUE pairs stored by your
operating system. They live OUTSIDE your Python code.

Think of them as sticky notes on your computer that any
program can read:

    API_KEY=abc123secret
    DATABASE_URL=postgres://localhost/mydb
    SECRET_PASSWORD=hunter42
    DEBUG=true

Your code reads the sticky note when it needs the value,
but the value is NEVER written in the code itself.
""")

# Your computer already has many environment variables:
print("--- Some existing environment variables ---")
print(f"  USERNAME:  {os.environ.get('USERNAME', 'N/A')}")
print(f"  PATH:      {os.environ.get('PATH', 'N/A')[:80]}...")
print(f"  OS:        {os.environ.get('OS', 'N/A')}")
print(f"  HOME:      {os.environ.get('HOME', os.environ.get('USERPROFILE', 'N/A'))}")
print()


# ---- Step 2: Why Use Them? ----
print("=" * 55)
print("2. Why Use Environment Variables?")
print("=" * 55)
print("""
THE PROBLEM:
  Imagine you write this code and push it to GitHub:

      api_key = "sk-abc123mySecretKey"    # <-- EXPOSED!
      requests.get(url, headers={"Authorization": api_key})

  ANYONE who sees your code now has your secret key!
  Hackers scan GitHub for exposed keys. This is a REAL problem
  that costs people real money.

THE SOLUTION:
  Store the key in an environment variable:

      api_key = os.environ.get("MY_API_KEY")
      requests.get(url, headers={"Authorization": api_key})

  Now your code is safe to share. The actual key lives on
  YOUR computer, not in the code.

RULE: NEVER put passwords, API keys, tokens, or secrets
      directly in your source code. EVER.
""")


# ---- Step 3: Reading Environment Variables with os.environ ----
print("=" * 55)
print("3. os.environ -- Reading Environment Variables")
print("=" * 55)

# os.environ is a dictionary-like object of all env vars.

# Method 1: os.environ["KEY"] -- raises KeyError if missing
print("--- Method 1: Direct access (crashes if missing) ---")
try:
    value = os.environ["THIS_DOES_NOT_EXIST"]
except KeyError:
    print("  KeyError! The variable doesn't exist.")
print()

# Method 2: os.environ.get("KEY") -- returns None if missing
print("--- Method 2: .get() with default (safe) ---")
api_key = os.environ.get("MY_API_KEY")          # Returns None if missing
debug = os.environ.get("DEBUG", "false")         # Returns "false" if missing

print(f"  MY_API_KEY: {api_key}")    # Probably None
print(f"  DEBUG:      {debug}")       # "false" (our default)
print()

# Method 3: os.getenv() -- same as .get() but shorter
print("--- Method 3: os.getenv() (shortcut) ---")
db_url = os.getenv("DATABASE_URL", "sqlite:///local.db")
print(f"  DATABASE_URL: {db_url}")
print()

# IMPORTANT: All environment variables are STRINGS!
# If you need a number or boolean, you must convert:
print("--- Environment variables are always strings ---")
os.environ["PORT"] = "8080"          # Setting a variable (for demo)
port_str = os.environ.get("PORT")
port_int = int(port_str)
print(f"  PORT as string: '{port_str}' (type: {type(port_str).__name__})")
print(f"  PORT as int:    {port_int} (type: {type(port_int).__name__})")
print()

# Clean up our demo variable:
del os.environ["PORT"]


# ---- Step 4: Setting Environment Variables ----
print("=" * 55)
print("4. Setting Environment Variables")
print("=" * 55)

# In Python (only lasts while your program runs):
os.environ["MY_APP_NAME"] = "PythonLearner"
os.environ["MY_APP_VERSION"] = "1.0"

print(f"  App name:    {os.environ['MY_APP_NAME']}")
print(f"  App version: {os.environ['MY_APP_VERSION']}")
print()

# In your TERMINAL (lasts for the terminal session):
print("--- Setting in terminal ---")
print("""
  On Mac/Linux:
      export MY_API_KEY="abc123"
      python my_script.py

  On Windows (Command Prompt):
      set MY_API_KEY=abc123
      python my_script.py

  On Windows (PowerShell):
      $env:MY_API_KEY = "abc123"
      python my_script.py
""")

# Clean up:
del os.environ["MY_APP_NAME"]
del os.environ["MY_APP_VERSION"]


# ---- Step 5: .env Files with python-dotenv ----
print("=" * 55)
print("5. .env Files with python-dotenv")
print("=" * 55)
print("""
Setting environment variables in the terminal every time is
tedious. A better approach: store them in a `.env` file!

Step 1: Install python-dotenv
    pip install python-dotenv

Step 2: Create a .env file in your project folder:

    # .env
    API_KEY=sk-abc123secret456
    DATABASE_URL=postgres://user:pass@localhost/mydb
    DEBUG=true
    SECRET_KEY=my-super-secret-key

Step 3: Load it in your Python code:

    from dotenv import load_dotenv
    load_dotenv()     # Reads .env and adds to os.environ

    api_key = os.environ.get("API_KEY")
""")

# Let's demonstrate by creating a temporary .env file:
env_content = """# This is a demo .env file
APP_NAME=WeatherApp
API_KEY=demo-key-12345
DEBUG=true
MAX_RETRIES=3
"""

# Write the .env file:
env_path = os.path.join(os.getcwd(), ".env.demo")
with open(env_path, "w") as f:
    f.write(env_content)
print(f"Created demo file: {env_path}")
print(f"Contents:")
print(env_content)

# Now load it with python-dotenv:
try:
    from dotenv import load_dotenv

    # Load from our demo file (normally you'd just call load_dotenv()):
    load_dotenv(env_path)

    print("--- Loaded from .env.demo ---")
    print(f"  APP_NAME:    {os.environ.get('APP_NAME')}")
    print(f"  API_KEY:     {os.environ.get('API_KEY')}")
    print(f"  DEBUG:       {os.environ.get('DEBUG')}")
    print(f"  MAX_RETRIES: {os.environ.get('MAX_RETRIES')}")
    print()

    # Remember: values are always strings! Convert as needed:
    debug = os.environ.get("DEBUG", "false").lower() == "true"
    retries = int(os.environ.get("MAX_RETRIES", "1"))
    print(f"  DEBUG as bool: {debug} (type: {type(debug).__name__})")
    print(f"  MAX_RETRIES as int: {retries} (type: {type(retries).__name__})")

except ImportError:
    print("  python-dotenv is not installed!")
    print("  Run: pip install python-dotenv")
    print()
    print("  Here's what the code would look like:")
    print("      from dotenv import load_dotenv")
    print("      load_dotenv()")
    print("      api_key = os.environ.get('API_KEY')")

# Clean up:
os.remove(env_path)
print(f"\n(Cleaned up {env_path})")
print()


# ---- Step 6: .env File Format Rules ----
print("=" * 55)
print("6. .env File Format Rules")
print("=" * 55)
print("""
A .env file is simple. Each line is KEY=VALUE:

    # Comments start with #
    SIMPLE_KEY=value
    QUOTED_VALUE="value with spaces"
    SINGLE_QUOTED='also works'
    NO_SPACES_AROUND_EQUALS=correct
    WRONG = this has spaces around = (avoid this!)

    # Multi-word values should be quoted:
    MESSAGE="Hello World"

    # Empty values are allowed:
    OPTIONAL_KEY=

    # Reference other variables (python-dotenv supports this):
    BASE_URL=https://api.example.com
    API_URL=${BASE_URL}/v1
""")


# ---- Step 7: .gitignore -- NEVER Commit .env Files! ----
print("=" * 55)
print("7. .gitignore -- Protecting Your Secrets")
print("=" * 55)
print("""
!!! CRITICAL SECURITY RULE !!!

NEVER commit your .env file to Git. NEVER push it to GitHub.

Your .env file contains SECRET KEYS and PASSWORDS.
If you push it to GitHub, anyone can see them.

HOW TO PROTECT:
1. Create a .gitignore file in your project root.
2. Add .env to it:

    # .gitignore
    .env
    .env.local
    .env.production
    *.env

3. Instead, create a .env.example file that shows the
   STRUCTURE without the actual values:

    # .env.example (safe to commit!)
    API_KEY=your-api-key-here
    DATABASE_URL=your-database-url-here
    DEBUG=true

4. Other developers copy .env.example to .env and fill
   in their own values.
""")

# Let's create a sample .gitignore:
gitignore_example = """# .gitignore example

# Environment files (NEVER commit these!)
.env
.env.local
.env.production
.env.staging
*.env

# Python
__pycache__/
*.pyc
*.pyo
venv/
.venv/

# IDE
.vscode/
.idea/
*.swp

# OS files
.DS_Store
Thumbs.db
"""

print("--- Sample .gitignore ---")
print(gitignore_example)


# ---- Step 8: Practical Pattern ----
print("=" * 55)
print("8. Practical Pattern: Config Module")
print("=" * 55)

# A common pattern: create a config.py that loads all settings.

config_code = '''
# config.py -- Load all settings from environment variables
import os

# Try to load .env file (optional, for development)
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass    # python-dotenv not installed, that's OK

# Application settings:
APP_NAME = os.getenv("APP_NAME", "MyApp")
DEBUG = os.getenv("DEBUG", "false").lower() == "true"
PORT = int(os.getenv("PORT", "8080"))

# API settings:
API_KEY = os.getenv("API_KEY")
API_BASE_URL = os.getenv("API_BASE_URL", "https://api.example.com")

# Database settings:
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///local.db")

# Validate required settings:
if not API_KEY:
    raise ValueError("API_KEY environment variable is required!")
'''

print("--- config.py pattern ---")
print(config_code)

# Then in your main code:
usage_code = '''
# main.py
from config import API_KEY, DEBUG, APP_NAME

print(f"Starting {APP_NAME} (debug={DEBUG})")
# Use API_KEY safely...
'''

print("--- Usage in main.py ---")
print(usage_code)


# ---- Step 9: Quick Reference ----
print("=" * 55)
print("9. Quick Reference")
print("=" * 55)
print("""
READING environment variables:
    os.environ["KEY"]              # KeyError if missing
    os.environ.get("KEY")          # None if missing
    os.environ.get("KEY", "default")  # default if missing
    os.getenv("KEY")               # Same as .get()
    os.getenv("KEY", "default")    # Same as .get(default)

SETTING environment variables:
    os.environ["KEY"] = "value"    # Only lasts this process

DELETING environment variables:
    del os.environ["KEY"]

LOADING from .env files:
    pip install python-dotenv
    from dotenv import load_dotenv
    load_dotenv()

FILE STRUCTURE:
    my_project/
        .env              # Your secrets (NEVER commit!)
        .env.example      # Template (safe to commit)
        .gitignore        # Lists .env to exclude it
        config.py         # Loads env vars into settings
        main.py           # Uses config.py
""")


# --- WHAT JUST HAPPENED? ---
# 1. Environment variables store sensitive data OUTSIDE your code.
# 2. os.environ is a dict-like object of all environment variables.
# 3. Use .get() with defaults to safely read variables.
# 4. All environment variable values are STRINGS (convert as needed).
# 5. python-dotenv loads .env files into os.environ automatically.
# 6. .env files hold your secrets locally.
# 7. .gitignore prevents .env from being committed to Git.
# 8. .env.example shows the structure without real values.
#
# Safe analogy recap:
#   .env file = The locked safe with your secrets
#   os.environ = The key to open the safe
#   .gitignore = The "DO NOT COPY" stamp on the safe
#   .env.example = A photo of the safe showing which slots exist


# --- KEY TAKEAWAYS ---
# 1. NEVER put secrets directly in your code
# 2. Use os.environ.get("KEY", "default") for safe access
# 3. All env var values are strings -- convert as needed
# 4. Use python-dotenv to load .env files automatically
# 5. ALWAYS add .env to .gitignore
# 6. Provide .env.example so others know what variables are needed
# 7. Create a config.py module to centralize all settings


# --- TRY IT YOURSELF ---
# 1. Print 5 environment variables that already exist on your system.
# 2. Set an environment variable in your terminal, then read it in Python.
# 3. Create a .env file with APP_NAME and SECRET_KEY, load it with dotenv.
# 4. Create a config.py that validates all required variables are set.
# 5. Create a .gitignore file that excludes .env and common Python files.
