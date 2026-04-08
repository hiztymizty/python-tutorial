# ============================================
# Level 5 - Lesson 10: The Standard Library
# ============================================
# Real-life analogy: Python comes with a giant Swiss Army knife.
# You don't need to buy extra tools for most tasks -- the standard
# library has a blade (module) for almost everything:
#   - Need math? There's a blade for that.
#   - Need random numbers? There's a blade for that.
#   - Need to work with files and folders? Blade for that too.
#   - Need today's date? Yep, there's a blade.
#
# The standard library is one of Python's biggest strengths. People
# call it "batteries included" -- everything you need is already there.
#
# What you'll learn:
# - math -- square roots, rounding, pi, powers
# - random -- random numbers, choices, shuffling
# - os -- working with files and directories
# - sys -- system-level information
# - datetime -- dates, times, and formatting
# ============================================


# --- THE CODE ---

# ================================================
# MODULE 1: math -- Your calculator on steroids
# ================================================
print("=" * 50)
print("MODULE 1: math")
print("=" * 50)

import math

# --- Square root ---
print("\n--- math.sqrt() -- square root ---")
print(f"math.sqrt(16)  = {math.sqrt(16)}")    # 4.0
print(f"math.sqrt(2)   = {math.sqrt(2)}")     # 1.4142...
print(f"math.sqrt(144) = {math.sqrt(144)}")   # 12.0

# --- Rounding up and down ---
print("\n--- math.ceil() and math.floor() -- rounding ---")
print(f"math.ceil(3.1)  = {math.ceil(3.1)}")   # 4  (always rounds UP)
print(f"math.ceil(3.9)  = {math.ceil(3.9)}")   # 4
print(f"math.floor(3.1) = {math.floor(3.1)}")  # 3  (always rounds DOWN)
print(f"math.floor(3.9) = {math.floor(3.9)}")  # 3

# ceil = ceiling (look up)
# floor = floor (look down)

# --- Pi ---
print("\n--- math.pi -- the constant pi ---")
print(f"math.pi = {math.pi}")
radius = 5
circumference = 2 * math.pi * radius
area = math.pi * radius ** 2
print(f"Circle with radius {radius}:")
print(f"  Circumference = {circumference:.2f}")
print(f"  Area = {area:.2f}")

# --- Power ---
print("\n--- math.pow() -- power/exponent ---")
print(f"math.pow(2, 10) = {math.pow(2, 10)}")   # 2^10 = 1024.0
print(f"math.pow(3, 3)  = {math.pow(3, 3)}")    # 27.0
# Note: math.pow always returns a float. You can also use ** operator.

# --- Other useful math functions ---
print("\n--- Other useful math functions ---")
print(f"math.factorial(5) = {math.factorial(5)}")  # 5! = 120
print(f"math.gcd(24, 36)  = {math.gcd(24, 36)}")  # Greatest common divisor = 12
print(f"math.log(100, 10) = {math.log(100, 10)}")  # Log base 10 of 100 = 2.0
print(f"math.inf           = {math.inf}")           # Infinity!
print(f"math.e             = {math.e}")             # Euler's number


# ================================================
# MODULE 2: random -- Rolling dice and picking cards
# ================================================
print("\n" + "=" * 50)
print("MODULE 2: random")
print("=" * 50)

import random

# --- Random integer ---
print("\n--- random.randint() -- random whole number ---")
die_roll = random.randint(1, 6)
print(f"Die roll (1-6): {die_roll}")

coin = random.randint(0, 1)
print(f"Coin flip (0=tails, 1=heads): {coin}")

lottery = random.randint(1, 1000000)
print(f"Lottery number (1-1,000,000): {lottery}")

# --- Random choice from a list ---
print("\n--- random.choice() -- pick one random item ---")
fruits = ["apple", "banana", "cherry", "date", "elderberry"]
print(f"Fruits: {fruits}")
print(f"Random fruit: {random.choice(fruits)}")

colors = ["red", "blue", "green", "yellow", "purple"]
print(f"Random color: {random.choice(colors)}")

# --- Shuffle a list ---
print("\n--- random.shuffle() -- shuffle items in place ---")
deck = ["Ace", "King", "Queen", "Jack", "10"]
print(f"Before shuffle: {deck}")
random.shuffle(deck)  # Modifies the list directly!
print(f"After shuffle:  {deck}")

# --- Random float ---
print("\n--- random.random() -- random float between 0 and 1 ---")
print(f"random.random() = {random.random()}")
print(f"random.random() = {random.random()}")
# To get a random float in a range, multiply and add:
temp = random.random() * 30 + 60  # Random between 60.0 and 90.0
print(f"Random temperature (60-90): {temp:.1f}")

# --- Random sample (multiple unique picks) ---
print("\n--- random.sample() -- pick several unique items ---")
numbers = list(range(1, 50))
lottery_picks = random.sample(numbers, 6)
print(f"Lottery picks (6 from 1-49): {sorted(lottery_picks)}")

# --- Practical example ---
print("\n--- Practical: random password generator ---")
import string
chars = string.ascii_letters + string.digits + "!@#$%"
password = "".join(random.choice(chars) for _ in range(12))
print(f"Random password: {password}")


# ================================================
# MODULE 3: os -- Talking to your operating system
# ================================================
print("\n" + "=" * 50)
print("MODULE 3: os")
print("=" * 50)

import os

# --- Current working directory ---
print("\n--- os.getcwd() -- where am I? ---")
current_dir = os.getcwd()
print(f"Current directory: {current_dir}")

# --- List files in a directory ---
print("\n--- os.listdir() -- what's in this folder? ---")
files = os.listdir(".")  # "." means current directory
print(f"Files in current directory (first 10):")
for f in files[:10]:
    print(f"  {f}")
if len(files) > 10:
    print(f"  ... and {len(files) - 10} more")

# --- Path operations ---
print("\n--- os.path -- working with file paths ---")

# Join paths safely (works on any operating system):
my_path = os.path.join("users", "alice", "documents", "notes.txt")
print(f"os.path.join: {my_path}")

# Check if a file or directory exists:
print(f"Does '.' exist?         {os.path.exists('.')}")
print(f"Is '.' a directory?     {os.path.isdir('.')}")
print(f"Does 'fake.txt' exist?  {os.path.exists('fake.txt')}")

# Get the file extension:
filename = "vacation_photo.jpg"
name, ext = os.path.splitext(filename)
print(f"Filename: {filename}")
print(f"  Name part: {name}")
print(f"  Extension: {ext}")

# Get just the filename from a full path:
full_path = os.path.join("home", "alice", "documents", "report.pdf")
print(f"Full path: {full_path}")
print(f"  Basename (filename): {os.path.basename(full_path)}")
print(f"  Dirname (folder):    {os.path.dirname(full_path)}")

# --- Environment variables ---
print("\n--- os.environ -- environment variables ---")
# Environment variables are settings your operating system stores.
home = os.environ.get("HOME") or os.environ.get("USERPROFILE", "Not found")
print(f"Home directory: {home}")


# ================================================
# MODULE 4: sys -- System-level information
# ================================================
print("\n" + "=" * 50)
print("MODULE 4: sys")
print("=" * 50)

import sys

# --- Command-line arguments ---
print("\n--- sys.argv -- command-line arguments ---")
print(f"sys.argv = {sys.argv}")
print(f"Script name: {sys.argv[0]}")
# If you ran: python myscript.py hello world
# sys.argv would be: ['myscript.py', 'hello', 'world']
# sys.argv[0] = script name
# sys.argv[1] = 'hello'
# sys.argv[2] = 'world'

# --- Python version ---
print(f"\n--- sys.version -- Python version ---")
print(f"Python version: {sys.version}")

# --- Platform ---
print(f"\n--- sys.platform -- what OS ---")
print(f"Platform: {sys.platform}")

# --- sys.exit() ---
print(f"\n--- sys.exit() -- stop the program ---")
print("sys.exit() stops your program immediately.")
print("sys.exit(0) means 'everything went fine'.")
print("sys.exit(1) means 'something went wrong'.")
print("(We won't call it here -- it would stop this lesson!)")

# --- Maximum integer size and recursion limit ---
print(f"\n--- Other sys info ---")
print(f"Max recursion depth: {sys.getrecursionlimit()}")
print(f"Python path (first 3):")
for p in sys.path[:3]:
    print(f"  {p}")


# ================================================
# MODULE 5: datetime -- Dates and times
# ================================================
print("\n" + "=" * 50)
print("MODULE 5: datetime")
print("=" * 50)

import datetime

# --- Today's date ---
print("\n--- datetime.date.today() -- what day is it? ---")
today = datetime.date.today()
print(f"Today: {today}")
print(f"  Year:  {today.year}")
print(f"  Month: {today.month}")
print(f"  Day:   {today.day}")

# --- Current date and time ---
print("\n--- datetime.datetime.now() -- date AND time ---")
now = datetime.datetime.now()
print(f"Now: {now}")
print(f"  Hour:   {now.hour}")
print(f"  Minute: {now.minute}")
print(f"  Second: {now.second}")

# --- Creating a specific date ---
print("\n--- Creating specific dates ---")
birthday = datetime.date(1990, 6, 15)
print(f"Birthday: {birthday}")

new_year = datetime.date(2025, 1, 1)
print(f"New Year 2025: {new_year}")

# --- Date arithmetic ---
print("\n--- Date arithmetic (how many days between?) ---")
date1 = datetime.date(2025, 1, 1)
date2 = datetime.date(2025, 12, 31)
difference = date2 - date1
print(f"From {date1} to {date2}: {difference.days} days")

days_alive = (today - birthday).days
print(f"Days since {birthday}: {days_alive} days")

# --- Adding days to a date ---
print("\n--- Adding days with timedelta ---")
one_week = datetime.timedelta(days=7)
next_week = today + one_week
print(f"Today:     {today}")
print(f"Next week: {next_week}")

thirty_days = datetime.timedelta(days=30)
in_a_month = today + thirty_days
print(f"In 30 days: {in_a_month}")

# --- Formatting dates ---
print("\n--- Formatting dates (strftime) ---")
now = datetime.datetime.now()

# strftime = "string format time"
print(f"Default:           {now}")
print(f"Date only:         {now.strftime('%Y-%m-%d')}")
print(f"US style:          {now.strftime('%m/%d/%Y')}")
print(f"Readable:          {now.strftime('%B %d, %Y')}")
print(f"With time:         {now.strftime('%Y-%m-%d %H:%M:%S')}")
print(f"Day of week:       {now.strftime('%A')}")
print(f"Short day + month: {now.strftime('%a, %b %d')}")

# Format codes:
# %Y = 4-digit year     %m = month (01-12)   %d = day (01-31)
# %H = hour (00-23)     %M = minute (00-59)  %S = second (00-59)
# %B = full month name   %b = short month     %A = full weekday
# %a = short weekday    %I = hour (01-12)     %p = AM/PM

# --- Practical example ---
print("\n--- Practical: countdown timer ---")
target_date = datetime.date(today.year, 12, 25)
if target_date < today:
    target_date = datetime.date(today.year + 1, 12, 25)
days_until_christmas = (target_date - today).days
print(f"Days until Christmas: {days_until_christmas}")

target_newyear = datetime.date(today.year + 1, 1, 1)
days_until_newyear = (target_newyear - today).days
print(f"Days until New Year:  {days_until_newyear}")


# --- WHAT JUST HAPPENED? ---
#
# We explored 5 essential modules from Python's standard library:
#
# math:
#   - sqrt(), ceil(), floor(), pi, pow(), factorial()
#   - Your scientific calculator
#
# random:
#   - randint(), choice(), shuffle(), random(), sample()
#   - Your dice, coin flipper, and card shuffler
#
# os:
#   - getcwd(), listdir(), path.join(), path.exists()
#   - Your file system navigator
#
# sys:
#   - argv, exit(), version, platform, path
#   - Your connection to the Python interpreter itself
#
# datetime:
#   - date.today(), datetime.now(), timedelta, strftime()
#   - Your calendar and clock


# --- KEY TAKEAWAYS ---
# 1. The standard library is "batteries included" -- tons of free tools.
# 2. math: for calculations (sqrt, pi, ceil, floor, pow).
# 3. random: for randomness (randint, choice, shuffle).
# 4. os: for file/folder operations (getcwd, listdir, path).
# 5. sys: for system info (argv, version, exit).
# 6. datetime: for dates/times (today, now, timedelta, strftime).
# 7. Always import at the top of your file.
# 8. There are MANY more modules -- explore docs.python.org/3/library/!


# --- TRY IT YOURSELF ---
# Challenge 1: Use math to calculate the hypotenuse of a right triangle
#              with sides 3 and 4. (Hint: sqrt(a**2 + b**2))
#
# Challenge 2: Use random to simulate rolling two dice 10 times.
#              Print each roll and whether it's a "double."
#
# Challenge 3: Use os.listdir() to count how many .py files are in
#              the current directory.
#
# Challenge 4: Use datetime to calculate how many days old you are.
#
# Challenge 5: Use datetime.strftime() to print today's date in this
#              format: "Wednesday, April 02, 2025"
