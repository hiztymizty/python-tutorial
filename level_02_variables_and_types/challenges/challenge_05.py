# ============================================
# Level 2 - Challenge 5: Type Conversion
# ============================================
#
# --- TASK 1: String to Number and Back ---
# a) Convert the string "100" to an integer, add 50 to it,
#    then convert the result back to a string.
#    Print each step with its type.
#
# b) Convert the string "3.14" to a float, multiply by 2,
#    then convert the result to an integer.
#    Print each step with its type.
#
# Hint: Use int(), float(), str(), and type()
# ============================================

# YOUR CODE HERE (Task 1):



# Expected output:
# a)
# Original: "100" (type: <class 'str'>)
# As integer: 100 (type: <class 'int'>)
# After adding 50: 150 (type: <class 'int'>)
# Back to string: "150" (type: <class 'str'>)
#
# b)
# Original: "3.14" (type: <class 'str'>)
# As float: 3.14 (type: <class 'float'>)
# After multiply by 2: 6.28 (type: <class 'float'>)
# As integer: 6 (type: <class 'int'>)


# ============================================
# --- TASK 2: Fix the Broken Code ---
# The code below has type errors. Fix each one WITHOUT
# changing the variable values -- only add type conversions.
#
# Hint: Think about what type each operation needs.
# ============================================

# Fix these lines (uncomment and add conversions):

# age = "25"
# next_year_age = age + 1
# print("Next year age:", next_year_age)

# price = 19.99
# message = "The price is $" + price
# print(message)

# quantity = "3"
# unit_price = 12.50
# total = quantity * unit_price
# print("Total:", total)

# hours = 8
# message = "You worked " + hours + " hours today."
# print(message)


# Expected output after fixing:
# Next year age: 26
# The price is $19.99
# Total: 37.5
# You worked 8 hours today.


# ============================================
# --- TASK 3: Predict the Output ---
# For each line, predict what the output will be
# BEFORE running. Write your prediction, then check.
#
# Hint: Remember int() truncates (doesn't round)!
# ============================================

# Prediction: ___
# print(int(7.9))

# Prediction: ___
# print(int(-7.9))

# Prediction: ___
# print(float(5))

# Prediction: ___
# print(str(True))

# Prediction: ___
# print(bool(""))

# Prediction: ___
# print(int(True) + int(False))

# Prediction: ___
# print(str(3) + str(4))

# Prediction: ___
# print(str(3 + 4))

# Prediction: ___
# print(int("3") + int("4"))


# ============================================
# --- TASK 4: Type Conversion Chain ---
# Start with the number 42.
# Convert it through this chain:
#   int -> str -> float -> bool -> int
#
# Print the value and type at each step.
#
# Hint: bool(42.0) is True, and int(True) is 1.
# ============================================

# YOUR CODE HERE (Task 4):



# Expected output:
# Step 1 (int): 42 <class 'int'>
# Step 2 (str): 42 <class 'str'>
# Step 3 (float): 42.0 <class 'float'>
# Step 4 (bool): True <class 'bool'>
# Step 5 (int): 1 <class 'int'>


# ============================================
# --- BONUS: Safe Conversion ---
# Write code that tries to convert a string to an integer.
# If the conversion fails, print a friendly error message
# instead of crashing.
#
# Test it with: "42", "hello", "3.14"
#
# Hint: Use try/except like we saw in the lesson.
# ============================================

# YOUR CODE HERE (Bonus):

test_values = ["42", "hello", "3.14"]

# For each value, try to convert to int and print the result
# or an error message.

# Expected output:
# "42" -> 42 (Success!)
# "hello" -> Cannot convert to integer!
# "3.14" -> Cannot convert to integer!
