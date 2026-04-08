# ============================================
# Level 2 - Lesson 3: Numbers
# ============================================
# Real-life analogy: Numbers in Python are like a CALCULATOR.
#
# Your calculator can handle whole numbers (integers) and
# decimal numbers (floats). Python works the same way, but
# it's way more powerful -- it can handle numbers with
# hundreds of digits without breaking a sweat!
#
# What you'll learn:
# - Integers (whole numbers) and floats (decimal numbers)
# - All arithmetic operators: +, -, *, /, //, %, **
# - Order of operations (PEMDAS)
# - Useful math functions: round(), abs(), min(), max()
# - The difference between integer and float division
# ============================================


# --- THE CODE ---

# Integers (whole numbers -- no decimal point)
print("--- Integers ---")
age = 25
population = 8000000000
negative_number = -42
zero = 0

print("Age:", age)
print("World population:", population)
print("Negative:", negative_number)
print("Zero:", zero)
print("Type of age:", type(age))       # <class 'int'>

# Floats (decimal numbers -- have a decimal point)
print("\n--- Floats ---")
price = 19.99
temperature = -3.5
pi = 3.14159
also_a_float = 7.0    # Even though it's a whole number, the .0 makes it a float

print("Price:", price)
print("Temperature:", temperature)
print("Pi:", pi)
print("Type of price:", type(price))   # <class 'float'>

# Arithmetic operators -- your Python calculator!
print("\n--- Arithmetic operators ---")
a = 15
b = 4

print(f"{a} + {b} =", a + b)      # Addition:        19
print(f"{a} - {b} =", a - b)      # Subtraction:     11
print(f"{a} * {b} =", a * b)      # Multiplication:  60
print(f"{a} / {b} =", a / b)      # Division:        3.75 (always returns a float!)
print(f"{a} // {b} =", a // b)    # Floor division:  3 (rounds DOWN to whole number)
print(f"{a} % {b} =", a % b)      # Modulo:          3 (the remainder after division)
print(f"{a} ** {b} =", a ** b)    # Exponent:        50625 (15 to the power of 4)

# Floor division explained
print("\n--- Floor division vs regular division ---")
print("7 / 2 =", 7 / 2)          # 3.5  (regular division -- gives exact answer)
print("7 // 2 =", 7 // 2)        # 3    (floor division -- chops off decimal)
print("-7 // 2 =", -7 // 2)      # -4   (rounds DOWN, not toward zero!)

# Modulo (remainder) explained
# Think of it like: "If I share 15 cookies among 4 people, how many are left over?"
print("\n--- Modulo (remainder) ---")
print("15 % 4 =", 15 % 4)        # 3  (15 / 4 = 3 remainder 3)
print("10 % 3 =", 10 % 3)        # 1  (10 / 3 = 3 remainder 1)
print("10 % 2 =", 10 % 2)        # 0  (10 / 2 = 5 remainder 0 -- it divides evenly!)

# Handy trick: use % 2 to check if a number is even or odd
number = 7
print(f"Is {number} even?", number % 2 == 0)  # False (7 is odd)
number = 8
print(f"Is {number} even?", number % 2 == 0)  # True (8 is even)

# Order of operations (PEMDAS / BODMAS)
# P - Parentheses first
# E - Exponents (powers)
# M/D - Multiplication and Division (left to right)
# A/S - Addition and Subtraction (left to right)
print("\n--- Order of operations (PEMDAS) ---")
result1 = 2 + 3 * 4          # 3 * 4 = 12, then 2 + 12 = 14
print("2 + 3 * 4 =", result1)

result2 = (2 + 3) * 4        # 2 + 3 = 5, then 5 * 4 = 20
print("(2 + 3) * 4 =", result2)

result3 = 2 ** 3 + 1         # 2 ** 3 = 8, then 8 + 1 = 9
print("2 ** 3 + 1 =", result3)

result4 = 10 - 3 * 2 + 1     # 3 * 2 = 6, then 10 - 6 + 1 = 5
print("10 - 3 * 2 + 1 =", result4)

# When in doubt, use parentheses! They make your code clearer.
monthly_pay = (50000 + 10000) / 12
print("Monthly pay:", monthly_pay)

# Useful built-in math functions
print("\n--- Useful math functions ---")
print("round(3.7):", round(3.7))          # 4
print("round(3.14159, 2):", round(3.14159, 2))  # 3.14 (round to 2 decimal places)
print("abs(-42):", abs(-42))              # 42 (absolute value -- removes the negative)
print("min(5, 3, 8, 1):", min(5, 3, 8, 1))    # 1 (smallest value)
print("max(5, 3, 8, 1):", max(5, 3, 8, 1))    # 8 (largest value)

# Integer vs float division
print("\n--- Integer vs float division ---")
print("10 / 3 =", 10 / 3)        # 3.3333... (/ ALWAYS gives a float)
print("10 / 2 =", 10 / 2)        # 5.0 (still a float, even though it divides evenly!)
print("10 // 3 =", 10 // 3)      # 3 (// gives an integer if both operands are integers)
print("10.0 // 3 =", 10.0 // 3)  # 3.0 (// with a float gives a float, but still floors)

# Mixing integers and floats
print("\n--- Mixing integers and floats ---")
result = 5 + 2.0    # int + float = float
print("5 + 2.0 =", result)
print("Type:", type(result))    # <class 'float'>

# Python "promotes" the integer to a float when you mix them.
# It's like converting everyone to the same language before talking.

# Augmented assignment operators (shortcuts for common operations)
print("\n--- Shortcut operators ---")
score = 100
print("Starting score:", score)

score += 10    # Same as: score = score + 10
print("After += 10:", score)       # 110

score -= 25    # Same as: score = score - 25
print("After -= 25:", score)       # 85

score *= 2     # Same as: score = score * 2
print("After *= 2:", score)        # 170

score //= 3   # Same as: score = score // 3
print("After //= 3:", score)      # 56


# --- WHAT JUST HAPPENED? ---
#
# age = 25
#   - This creates an INTEGER (int). Integers are whole numbers without decimals.
#   - Python can handle integers of any size -- no limit!
#
# price = 19.99
#   - This creates a FLOAT. Floats are numbers with decimal points.
#   - Even 7.0 is a float because of that decimal point.
#
# a / b  (15 / 4 = 3.75)
#   - Regular division ALWAYS returns a float, even if it divides evenly.
#   - 10 / 2 returns 5.0, not 5.
#
# a // b  (15 // 4 = 3)
#   - Floor division rounds DOWN to the nearest whole number.
#   - "Floor" means "round toward negative infinity."
#   - That's why -7 // 2 = -4 (not -3). It rounds DOWN, not toward zero.
#
# a % b  (15 % 4 = 3)
#   - Modulo gives you the REMAINDER after division.
#   - 15 divided by 4 is 3 with a remainder of 3.
#   - Super useful for checking if numbers are even/odd or for cycling through things.
#
# a ** b  (15 ** 4 = 50625)
#   - The double asterisk means "to the power of."
#   - 15 ** 4 = 15 * 15 * 15 * 15 = 50625
#
# score += 10
#   - This is a shortcut for: score = score + 10
#   - It reads the old value, adds 10, and stores the result back.
#   - Works with all operators: -=, *=, /=, //=, %=, **=


# --- KEY TAKEAWAYS ---
# 1. Integers (int) are whole numbers: 42, -7, 0
# 2. Floats (float) are decimal numbers: 3.14, -0.5, 7.0
# 3. Division (/) ALWAYS returns a float. Floor division (//) rounds down.
# 4. Modulo (%) gives the remainder. Great for even/odd checks.
# 5. Exponents use **: 2 ** 3 = 8
# 6. PEMDAS: Parentheses, Exponents, Multiplication/Division, Addition/Subtraction
# 7. Useful functions: round(), abs(), min(), max()
# 8. Mixing int and float always gives a float.
# 9. Use shortcut operators: +=, -=, *=, /=, //=, %=, **=


# --- TRY IT YOURSELF ---
# Challenge 1: Calculate the area of a rectangle with width 7.5 and height 3.2
#
# Challenge 2: You have 17 cookies and 5 friends. How many cookies does each
#              friend get? How many are left over? (Use // and %)
#
# Challenge 3: Convert 98.6 degrees Fahrenheit to Celsius.
#              Formula: C = (F - 32) * 5 / 9
