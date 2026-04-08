# ============================================
# Level 3 - Lesson 3: Logical Operators
# ============================================
# Real-life analogy: You're ordering food at a restaurant.
# - "I want pizza AND a drink" -> You only get your order if BOTH are available.
# - "I want pizza OR pasta"    -> You're happy if at LEAST ONE is available.
# - "I do NOT want dessert"    -> You flip your answer (yes becomes no).
#
# What you'll learn:
# - and  -> Both conditions must be True
# - or   -> At least one condition must be True
# - not  -> Flips True to False (and False to True)
# - Combining multiple conditions
# - Order of evaluation
# ============================================


# --- THE CODE ---

# ---- The "and" operator ----
# BOTH conditions must be True for the result to be True
print("--- The 'and' operator ---")

age = 25
has_license = True

if age >= 18 and has_license:
    print("You can drive!")
else:
    print("You cannot drive.")

# Let's see all the possibilities:
print(f"True  and True  = {True and True}")    # True  (both are True)
print(f"True  and False = {True and False}")   # False (one is False)
print(f"False and True  = {False and True}")   # False (one is False)
print(f"False and False = {False and False}")  # False (both are False)

# Think of "and" like a strict teacher: EVERYTHING must be correct.


# ---- The "or" operator ----
# At LEAST ONE condition must be True for the result to be True
print("\n--- The 'or' operator ---")

is_weekend = True
is_holiday = False

if is_weekend or is_holiday:
    print("You can sleep in!")
else:
    print("Time to wake up for work!")

# Let's see all the possibilities:
print(f"True  or True  = {True or True}")    # True  (at least one is True)
print(f"True  or False = {True or False}")   # True  (at least one is True)
print(f"False or True  = {False or True}")   # True  (at least one is True)
print(f"False or False = {False or False}")  # False (NEITHER is True)

# Think of "or" like a lenient teacher: just ONE correct answer is enough.


# ---- The "not" operator ----
# Flips True to False and False to True
print("\n--- The 'not' operator ---")

is_raining = False

if not is_raining:
    print("No rain! Let's go for a walk!")
else:
    print("It's raining. Stay inside.")

print(f"not True  = {not True}")    # False (flipped!)
print(f"not False = {not False}")   # True  (flipped!)

# Think of "not" like saying the opposite of something.


# ---- Combining conditions ----
print("\n--- Combining multiple conditions ---")

# Example 1: Amusement park ride requirements
height = 140  # in cm
age = 12

if age >= 10 and height >= 130:
    print("You can ride the roller coaster!")
elif age >= 10 or height >= 130:
    print("You meet ONE requirement but not both.")
else:
    print("Sorry, you can't ride this yet.")

# Example 2: Login system
username = "admin"
password = "secret123"

if username == "admin" and password == "secret123":
    print("\nLogin successful! Welcome, admin!")
else:
    print("\nInvalid username or password.")

# Example 3: Discount eligibility
is_student = True
is_senior = False
is_member = True

if is_student or is_senior or is_member:
    print("\nYou qualify for a discount!")
else:
    print("\nNo discount available.")


# ---- Practical example: Validating input ----
print("\n--- Validating input ---")

username = "player1"

# Check that username is not empty AND is the right length
if len(username) >= 3 and len(username) <= 20:
    print(f"Username '{username}' is valid!")
else:
    print("Username must be between 3 and 20 characters.")


# ---- Chaining comparisons (Python shortcut!) ----
print("\n--- Chaining comparisons ---")

# Instead of writing: age >= 13 and age <= 19
# Python lets you write it like math:
age = 16
if 13 <= age <= 19:
    print(f"Age {age}: You are a teenager!")

# This works for any chain:
score = 85
if 80 <= score <= 89:
    print(f"Score {score}: That's a B!")


# ---- Order of operations ----
print("\n--- Order of operations ---")

# Python evaluates in this order:
# 1. not  (first)
# 2. and  (second)
# 3. or   (third)

# Example:
a = True
b = False
c = True

result = a or b and c
print(f"True or False and True = {result}")  # True
# Why? "b and c" is evaluated first (False and True = False)
# Then "a or False" = True

# Use parentheses to make it clear!
result_with_parens = (a or b) and c
print(f"(True or False) and True = {result_with_parens}")  # True

# Another example where order matters:
result1 = not True and False
print(f"not True and False = {result1}")       # False (not True = False, then False and False = False)

result2 = not (True and False)
print(f"not (True and False) = {result2}")     # True (True and False = False, then not False = True)

# TIP: When in doubt, use parentheses! They make your code easier to read.


# ---- Common real-world patterns ----
print("\n--- Common patterns ---")

# Pattern 1: Checking if a value is in a range
temperature = 72
if temperature >= 65 and temperature <= 80:
    print(f"{temperature}F is comfortable!")

# Pattern 2: Checking if something is NOT a certain value
color = "blue"
if color != "red" and color != "green":
    print(f"The color is {color} (not red or green)")

# Pattern 3: Checking multiple options (using "or")
day = "Saturday"
if day == "Saturday" or day == "Sunday":
    print(f"{day} is a weekend!")

# Pattern 4: A cleaner way to check multiple options (preview of future lesson)
if day in ["Saturday", "Sunday"]:
    print(f"{day} is a weekend! (using 'in' operator)")


# --- WHAT JUST HAPPENED? ---
# - "and" is like a chain: ALL links must hold for it to be True
# - "or" is like a safety net: just ONE True is enough
# - "not" flips the answer: True becomes False, False becomes True
# - You can combine as many conditions as you need
# - Python has an order: not first, then and, then or
# - Use parentheses to control the order and improve readability


# --- KEY TAKEAWAYS ---
# 1. "and" -> Both must be True.  Think: strict teacher.
# 2. "or"  -> At least one True.  Think: lenient teacher.
# 3. "not" -> Flips the value.    Think: saying the opposite.
# 4. Evaluation order: not -> and -> or. Use parentheses when in doubt!
# 5. Python allows chained comparisons: 1 <= x <= 10 (no "and" needed)
# 6. These operators let you build complex, real-world decision logic.


# --- TRY IT YOURSELF ---
# Challenge 1: Create a "Can you ride?" checker that requires:
#              - Age >= 12  AND  Height >= 120cm  AND  No heart condition
#
# Challenge 2: Create a discount calculator:
#              - Students get 20% off
#              - Seniors (65+) get 15% off
#              - If someone is BOTH a student and a senior, they get 30% off
#              - Everyone else pays full price
#
# Challenge 3: What does this print? Try to guess before running it:
#              print(not (True and False) or (False and not True))
