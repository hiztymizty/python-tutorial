# ============================================
# Level 3 - Lesson 1: Comparison Operators
# ============================================
# Real-life analogy: You're at a grocery store comparing prices.
# "Is this apple cheaper than that one?" "Are these two brands the same price?"
# Every comparison gives you a simple answer: Yes (True) or No (False).
#
# What you'll learn:
# - The 6 comparison operators: ==, !=, <, >, <=, >=
# - Comparing numbers
# - Comparing strings
# - How every comparison returns True or False
# ============================================


# --- THE CODE ---

# ---- Equal to (==) ----
# "Are these two things the same?"
print("--- Equal to (==) ---")
print(5 == 5)        # True  -- 5 is equal to 5
print(5 == 3)        # False -- 5 is NOT equal to 3
print("hello" == "hello")  # True  -- same text
print("hello" == "Hello")  # False -- lowercase h is NOT the same as uppercase H

# ---- Not equal to (!=) ----
# "Are these two things different?"
print("\n--- Not equal to (!=) ---")
print(5 != 3)        # True  -- 5 IS different from 3
print(5 != 5)        # False -- 5 is NOT different from 5 (they're the same!)
print("cat" != "dog")  # True  -- "cat" and "dog" are different words

# ---- Less than (<) ----
# "Is the first thing smaller than the second?"
print("\n--- Less than (<) ---")
print(3 < 5)         # True  -- 3 is less than 5
print(5 < 3)         # False -- 5 is NOT less than 3
print(5 < 5)         # False -- 5 is NOT less than 5 (they're equal)

# ---- Greater than (>) ----
# "Is the first thing bigger than the second?"
print("\n--- Greater than (>) ---")
print(5 > 3)         # True  -- 5 is greater than 3
print(3 > 5)         # False -- 3 is NOT greater than 5
print(5 > 5)         # False -- 5 is NOT greater than 5 (they're equal)

# ---- Less than or equal to (<=) ----
# "Is the first thing smaller OR the same?"
print("\n--- Less than or equal to (<=) ---")
print(3 <= 5)        # True  -- 3 is less than 5
print(5 <= 5)        # True  -- 5 equals 5, so this counts!
print(7 <= 5)        # False -- 7 is NOT less than or equal to 5

# ---- Greater than or equal to (>=) ----
# "Is the first thing bigger OR the same?"
print("\n--- Greater than or equal to (>=) ---")
print(5 >= 3)        # True  -- 5 is greater than 3
print(5 >= 5)        # True  -- 5 equals 5, so this counts!
print(3 >= 5)        # False -- 3 is NOT greater than or equal to 5


# ---- Comparing strings ----
# Python compares strings alphabetically (like a dictionary)
print("\n--- Comparing strings ---")
print("apple" < "banana")   # True  -- "apple" comes before "banana" alphabetically
print("zebra" < "apple")    # False -- "zebra" comes AFTER "apple"
print("A" < "a")            # True  -- uppercase letters come before lowercase


# ---- Storing comparisons in variables ----
# Comparisons return True or False, and you can save that result!
print("\n--- Storing results in variables ---")
price_apple = 1.50
price_banana = 0.75

apple_is_cheaper = price_apple < price_banana
print(f"Apple costs ${price_apple}, Banana costs ${price_banana}")
print(f"Is the apple cheaper? {apple_is_cheaper}")  # False

same_price = price_apple == price_banana
print(f"Are they the same price? {same_price}")      # False


# ---- Common mistake: = vs == ----
print("\n--- Common mistake: = vs == ---")
x = 10       # This ASSIGNS the value 10 to x (single =)
print(x == 10)  # This CHECKS if x equals 10 (double ==) -> True
# Remember: = means "put this value in the box"
#           == means "are these two things the same?"


# --- WHAT JUST HAPPENED? ---
# - == checks if two values are the same (equal)
# - != checks if two values are different (not equal)
# - <  checks if the left value is smaller
# - >  checks if the left value is bigger
# - <= checks if the left value is smaller OR equal
# - >= checks if the left value is bigger OR equal
# - Every comparison gives back either True or False
# - Strings are compared alphabetically
# - You can store True/False results in variables


# --- KEY TAKEAWAYS ---
# 1. Comparison operators ALWAYS return True or False (these are called "booleans")
# 2. Use == (double equals) to compare, NOT = (single equals, which assigns values)
# 3. String comparison is case-sensitive: "Hello" != "hello"
# 4. Strings are compared alphabetically (uppercase letters come before lowercase)
# 5. You can save comparison results in variables for later use


# --- TRY IT YOURSELF ---
# Challenge 1: Create two variables with your age and a friend's age.
#              Print whether you are older, younger, or the same age.
#
# Challenge 2: Compare two grocery item prices and print which is cheaper.
#
# Challenge 3: What do you think "10" == 10 returns? Try it!
#              (Hint: one is a string, one is a number)
