# ============================================
# Level 1 - Challenge 6: Predict the Output
# ============================================
# Lesson: 06 - How Python Reads Code
#
# Task:
#   For each code block below, PREDICT what the output will be
#   by writing your answer in a comment. Then run this file to
#   check if you were right!
#
#   This is an execution order quiz. Remember:
#   - Python runs code top to bottom
#   - Variables can be overwritten
#   - You must define before you use
#   - Python does math before printing
#
# Hint:
#   Trace through the code like Python does: start at the top,
#   go line by line. Keep track of what each variable holds at
#   each step. Write it down on paper if it helps!
# ============================================


# ---- PUZZLE 1 ----
# What will this print? Write your prediction below:
# My prediction:
#
a = 5
b = 10
print(a + b)
a = 20
print(a + b)

print()

# ---- PUZZLE 2 ----
# What will this print? Write your prediction below:
# My prediction:
#
word = "Hello"
print(word)
word = "World"
print(word)
word = "Python"
print(word)

print()

# ---- PUZZLE 3 ----
# What will this print? Write your prediction below:
# My prediction:
#
x = 2
x = x + 3
print(x)
x = x * 2
print(x)

print()

# ---- PUZZLE 4 ----
# What will this print? Write your prediction below:
# My prediction:
#
first = "Good"
second = "Morning"
print(first, second)
second = "Evening"
print(first, second)
first = "Bad"
print(first, second)

print()

# ---- PUZZLE 5 (Tricky!) ----
# What will this print? Write your prediction below:
# My prediction:
#
num = 10
print("Start:", num)
num = num + 5
print("After +5:", num)
num = num - 3
print("After -3:", num)
num = num * 2
print("After *2:", num)


print()
print("=" * 40)
print("How many did you get right?")
print("5/5 = Amazing! You think like Python!")
print("3-4 = Great job! Review the ones you missed.")
print("0-2 = No worries! Re-read Lesson 6 and try again.")
print("=" * 40)


# BONUS CHALLENGE: Fix the broken code!
# The code below has the lines in the WRONG order.
# Rearrange them (cut and paste) so the program works
# and prints:
#   Result: 150
#
# Currently broken -- uncomment and fix the order:
# print("Result:", result)
# second_number = 50
# result = first_number + second_number
# first_number = 100


# Expected output for puzzles:
# 15
# 30
#
# Hello
# World
# Python
#
# 5
# 10
#
# Good Morning
# Good Evening
# Bad Evening
#
# Start: 10
# After +5: 15
# After -3: 12
# After *2: 24
#
# ========================================
# How many did you get right?
# 5/5 = Amazing! You think like Python!
# 3-4 = Great job! Review the ones you missed.
# 0-2 = No worries! Re-read Lesson 6 and try again.
# ========================================
