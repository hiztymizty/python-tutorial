# ============================================
# Level 2 - Lesson 4: Booleans
# ============================================
# Real-life analogy: Booleans are like LIGHT SWITCHES.
#
# A light switch has exactly two positions: ON or OFF.
# In Python, a boolean has exactly two values: True or False.
# Every yes/no question in your program comes down to a boolean.
#
# "Is the user logged in?" -> True or False
# "Is the password correct?" -> True or False
# "Is the number greater than 10?" -> True or False
#
# What you'll learn:
# - True and False values
# - Truthy and falsy values (what Python considers "true-ish" or "false-ish")
# - The bool() function
# - Booleans with comparison operators (preview of Level 3)
# ============================================


# --- THE CODE ---

# Creating booleans
print("--- Booleans: True and False ---")
is_sunny = True
is_raining = False

print("Is it sunny?", is_sunny)       # True
print("Is it raining?", is_raining)   # False
print("Type:", type(is_sunny))         # <class 'bool'>

# IMPORTANT: True and False must be capitalized!
# true and false would cause an error.

# Comparison operators (these PRODUCE booleans)
print("\n--- Comparison operators (preview of Level 3) ---")
age = 18

print("age == 18:", age == 18)     # True  (is equal to?)
print("age != 18:", age != 18)     # False (is NOT equal to?)
print("age > 10:", age > 10)       # True  (greater than?)
print("age < 10:", age < 10)       # False (less than?)
print("age >= 18:", age >= 18)     # True  (greater than or equal to?)
print("age <= 17:", age <= 17)     # False (less than or equal to?)

# Note: == (double equals) CHECKS equality
#        = (single equals) ASSIGNS a value
# This is a very common beginner mistake!

# Booleans from string comparisons
print("\n--- String comparisons ---")
name = "Alice"
print("name == 'Alice':", name == "Alice")     # True
print("name == 'alice':", name == "alice")     # False (case matters!)
print("name != 'Bob':", name != "Bob")         # True

# Truthy and Falsy values
# In Python, EVERY value can be treated as True or False.
# Some values are "falsy" (Python treats them as False).
# Everything else is "truthy" (Python treats them as True).
print("\n--- Truthy and Falsy values ---")

# These are ALL the falsy values in Python:
print("Falsy values:")
print("  bool(False):", bool(False))       # False (obviously)
print("  bool(0):", bool(0))               # False (zero is falsy)
print("  bool(0.0):", bool(0.0))           # False (zero float is falsy)
print("  bool(''):", bool(""))             # False (empty string is falsy)
print("  bool(None):", bool(None))         # False (None means "nothing")
print("  bool([]):", bool([]))             # False (empty list is falsy)

# Everything else is truthy!
print("\nTruthy values:")
print("  bool(True):", bool(True))         # True
print("  bool(1):", bool(1))               # True (any non-zero number)
print("  bool(-5):", bool(-5))             # True (even negative numbers!)
print("  bool(3.14):", bool(3.14))         # True
print("  bool('hello'):", bool("hello"))   # True (any non-empty string)
print("  bool(' '):", bool(" "))           # True (a space is a character!)
print("  bool([1,2]):", bool([1, 2]))      # True (non-empty list)

# The bool() function
# Converts any value to its boolean equivalent
print("\n--- The bool() function ---")
print("bool(42):", bool(42))         # True
print("bool(0):", bool(0))           # False
print("bool('hi'):", bool("hi"))     # True
print("bool(''):", bool(""))         # False

# Why does this matter?
# Because Python uses truthiness in if statements (coming in Level 3).
# For now, just know:
#   - 0, 0.0, empty string "", and None are considered False
#   - Everything else is considered True

# Booleans are actually numbers!
print("\n--- Booleans as numbers ---")
print("True + True:", True + True)     # 2 (True = 1)
print("True * 5:", True * 5)           # 5
print("False + 10:", False + 10)       # 10 (False = 0)

# This is a fun fact, but you probably won't use this often.
# It's just good to know that True = 1 and False = 0 under the hood.

# Practical example: checking if a value exists
print("\n--- Practical example ---")
username = "alice_wonder"
password = ""

# You can think of this as: "Does the username have something in it?"
print("Has username?", bool(username))   # True (it has text)
print("Has password?", bool(password))   # False (empty string)


# --- WHAT JUST HAPPENED? ---
#
# is_sunny = True
#   - We created a boolean variable set to True.
#   - Booleans are their own type (bool), separate from strings or numbers.
#   - They MUST be capitalized: True and False, not true and false.
#
# age == 18
#   - The == operator COMPARES two values and returns True or False.
#   - Don't confuse == (comparison) with = (assignment)!
#   - age = 18 means "put 18 into the age box"
#   - age == 18 means "is what's in the age box equal to 18?"
#
# bool(0) -> False, bool("") -> False
#   - Python considers certain "empty" or "zero" values as falsy.
#   - The rule of thumb: "nothing" and "zero" are False, everything else is True.
#   - 0 is "zero", so it's False.
#   - "" is "nothing" (empty text), so it's False.
#   - None literally means "nothing", so it's False.
#   - But " " (a space) IS something, so it's True!
#
# True + True = 2
#   - Under the hood, True is stored as the number 1, False as 0.
#   - So True + True = 1 + 1 = 2. This is a Python quirk.


# --- KEY TAKEAWAYS ---
# 1. Booleans have only two values: True and False (capitalized!).
# 2. Comparison operators (==, !=, >, <, >=, <=) produce booleans.
# 3. == checks equality. = assigns a value. Don't mix them up!
# 4. Falsy values: False, 0, 0.0, "", None, [] (empty containers).
# 5. Truthy values: everything that isn't falsy.
# 6. bool() converts any value to True or False.
# 7. Under the hood, True = 1 and False = 0.
# 8. String comparison is case-sensitive: "Alice" != "alice".


# --- TRY IT YOURSELF ---
# Challenge 1: Create a variable called is_adult and set it to True if
#              your age is 18 or older (using a comparison).
#
# Challenge 2: Try bool() on these values and predict the result BEFORE running:
#              0, 1, -1, "", "0", " ", None, 100, 0.0, "False"
#
# Challenge 3: What is bool("False")? Why? (Hint: it might surprise you!)
