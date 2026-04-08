# ============================================
# Level 1 - Challenge 5: Comment Detective
# ============================================
# Lesson: 05 - Comments
#
# Task:
#   This challenge has THREE parts:
#
#   Part A: The code below has NO comments. Add a comment above
#           each line explaining what it does and WHY. Focus on
#           the WHY, not just the WHAT.
#
#   Part B: Write a multi-line comment (using triple quotes) that
#           describes what the entire program in Part A does.
#
#   Part C: There are 3 print() statements below Part A. "Comment
#           out" exactly ONE of them so only two run.
#
# Hint:
#   - Good comments explain WHY, not just WHAT
#   - Bad:  # set price to 50
#   - Good: # base price of a movie ticket in dollars
#   - Use # for single-line comments
#   - Use """ ... """ for multi-line comments
#   - To "comment out" a line, add # at the beginning
# ============================================

# Part A: Add comments to explain this code (add your comment ABOVE each line)

price = 50
quantity = 4
subtotal = price * quantity
tax = subtotal * 0.10
total = subtotal + tax
print("Subtotal:", subtotal)
print("Tax:", tax)
print("Total:", total)

# Part B: Write a multi-line comment below describing what the
# Part A code does overall:

# YOUR MULTI-LINE COMMENT HERE:


# Part C: Comment out exactly ONE of these three lines so only two print:
print("I am line 1")
print("I am line 2")
print("I am line 3")


# Expected output (after Part C -- only 2 of the 3 lines print):
# Subtotal: 200
# Tax: 20.0
# Total: 220.0
# I am line 1
# I am line 3
