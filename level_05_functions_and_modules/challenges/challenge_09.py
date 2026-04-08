# ============================================
# Level 5 - Challenge 9: Standard Library Modules
# ============================================
# Objective: Import and use 3 different standard library modules
# to solve practical problems.
# ============================================


# --- TASK 1: math module ---
# Use the math module to:
# a) Calculate the area of a circle with radius 7.5
# b) Calculate the hypotenuse of a right triangle with sides 5 and 12
#    (Hint: hypotenuse = sqrt(a^2 + b^2))
# c) Round 17.3 up to the nearest integer (use ceil)
# d) Round 17.8 down to the nearest integer (use floor)
# e) Find the factorial of 7 (7!)

# Your code here:


# --- TASK 2: random module ---
# Use the random module to:
# a) Generate a random number between 1 and 100
# b) Pick a random item from: ["pizza", "sushi", "tacos", "pasta", "burger"]
# c) Shuffle the list [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# d) Generate a list of 5 random numbers between 1 and 50
# e) Simulate flipping a coin 10 times and count heads vs tails

# Your code here:


# --- TASK 3: datetime module ---
# Use the datetime module to:
# a) Print today's date
# b) Print the current time
# c) Calculate how many days until New Year's Day next year
# d) Print today's date formatted as "Monday, January 01, 2025"
# e) Calculate what date it will be 100 days from now

# Your code here:


# --- BONUS: Combine all three ---
# Create a "Daily Fortune" program that:
# 1. Shows today's date formatted nicely (datetime)
# 2. Generates a "lucky number" between 1 and 99 (random)
# 3. Picks a random fortune from a list (random)
# 4. Calculates your "power level" as the lucky number's square root (math)

# Your code here:


# ============================================
# SOLUTIONS
# ============================================
#
#
#
#
#
#
#
#
#
#
#
#
#
#

# --- SOLUTIONS ---

import math
import random
import datetime

print("=== Challenge 9 Solutions ===\n")

# TASK 1:
print("--- Task 1: math module ---")

# a) Area of circle
radius = 7.5
area = math.pi * radius ** 2
print(f"a) Circle area (r={radius}): {area:.2f}")

# b) Hypotenuse
a, b = 5, 12
hypotenuse = math.sqrt(a**2 + b**2)
print(f"b) Hypotenuse ({a}, {b}): {hypotenuse}")

# c) Ceil
print(f"c) ceil(17.3): {math.ceil(17.3)}")

# d) Floor
print(f"d) floor(17.8): {math.floor(17.8)}")

# e) Factorial
print(f"e) 7! = {math.factorial(7)}")


# TASK 2:
print("\n--- Task 2: random module ---")

# a) Random number 1-100
print(f"a) Random (1-100): {random.randint(1, 100)}")

# b) Random food
foods = ["pizza", "sushi", "tacos", "pasta", "burger"]
print(f"b) Random food: {random.choice(foods)}")

# c) Shuffle
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
random.shuffle(numbers)
print(f"c) Shuffled: {numbers}")

# d) Five random numbers
five_random = [random.randint(1, 50) for _ in range(5)]
print(f"d) Five random (1-50): {five_random}")

# e) Coin flip simulation
flips = [random.choice(["Heads", "Tails"]) for _ in range(10)]
heads = flips.count("Heads")
tails = flips.count("Tails")
print(f"e) 10 coin flips: {flips}")
print(f"   Heads: {heads}, Tails: {tails}")


# TASK 3:
print("\n--- Task 3: datetime module ---")

# a) Today's date
today = datetime.date.today()
print(f"a) Today: {today}")

# b) Current time
now = datetime.datetime.now()
print(f"b) Current time: {now.strftime('%H:%M:%S')}")

# c) Days until New Year
next_new_year = datetime.date(today.year + 1, 1, 1)
days_left = (next_new_year - today).days
print(f"c) Days until New Year {today.year + 1}: {days_left}")

# d) Formatted date
formatted = today.strftime("%A, %B %d, %Y")
print(f"d) Formatted: {formatted}")

# e) 100 days from now
future = today + datetime.timedelta(days=100)
print(f"e) 100 days from now: {future}")


# BONUS:
print("\n--- Bonus: Daily Fortune ---")
print(f"Date: {today.strftime('%A, %B %d, %Y')}")

lucky_number = random.randint(1, 99)
print(f"Lucky Number: {lucky_number}")

fortunes = [
    "Today is your day to shine!",
    "A pleasant surprise is waiting for you.",
    "Your creativity will lead to success.",
    "Good things come to those who code.",
    "An unexpected opportunity will appear.",
    "Your hard work is about to pay off.",
    "Today is perfect for learning something new.",
]
print(f"Fortune: {random.choice(fortunes)}")

power_level = math.sqrt(lucky_number)
print(f"Power Level: {power_level:.2f}")
