# ============================================
# Level 2 - Challenge 8: Fix Badly Named Variables
# ============================================
#
# --- TASK 1: Rename the variables ---
# The code below WORKS but uses TERRIBLE variable names.
# Rename ALL the variables to be descriptive and follow
# Python's snake_case convention.
#
# DO NOT change the logic or output -- only change the names!
#
# Hint: Read the code to understand what each variable
#       represents, then choose a name that describes it.
# ============================================

# BAD CODE -- rename these variables!

a = "John"
b = "Doe"
c = 35
d = 75000
e = 0.22
f = d * e
g = d - f
h = g / 12

print("--- Employee Pay Stub ---")
print(f"Name: {a} {b}")
print(f"Age: {c}")
print(f"Annual Salary: ${d:,.2f}")
print(f"Tax Rate: {e:.0%}")
print(f"Tax Amount: ${f:,.2f}")
print(f"After-Tax Income: ${g:,.2f}")
print(f"Monthly Take-Home: ${h:,.2f}")

# YOUR IMPROVED CODE HERE (Task 1):
# (Rewrite the code above with better variable names)



# ============================================
# --- TASK 2: Spot the naming problems ---
# Each variable below has a naming problem.
# Explain what's wrong and provide a better name.
#
# Write your answers as comments.
# ============================================

# Problem 1:
myName = "Alice"
# What's wrong? ___
# Better name: ___

# Problem 2:
x = 72
# What's wrong? ___
# Better name: ___

# Problem 3:
# list = [1, 2, 3, 4, 5]
# What's wrong? ___
# Better name: ___

# Problem 4:
data = "alice@email.com"
# What's wrong? ___
# Better name: ___

# Problem 5:
flg = True
# What's wrong? ___
# Better name: ___

# Problem 6:
theNumberOfStudentsInTheClassroom = 30
# What's wrong? ___
# Better name: ___


# ============================================
# --- TASK 3: Write self-documenting code ---
# Write a small program (10-15 lines) that calculates
# a restaurant tip. Use variable names SO GOOD that
# someone can understand the code without ANY comments.
#
# Include:
# - Meal cost
# - Tip percentage
# - Tip amount
# - Total bill
# - Number of people splitting
# - Amount per person
#
# Hint: If you need comments to explain what a variable
#       is, the name isn't good enough!
# ============================================

# YOUR CODE HERE (Task 3):



# Expected output example:
# --- Restaurant Bill ---
# Meal Cost: $84.50
# Tip (20%): $16.90
# Total Bill: $101.40
# Split 4 ways: $25.35 per person
