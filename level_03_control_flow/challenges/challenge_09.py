# ============================================
# Level 3 - Challenge 9: Multiplication Table
# ============================================
#
# --- TASK 1: Single Number Table ---
# Ask for a number (use a variable, not input()) and
# print its multiplication table from 1 to 10.
#
# Hint: Use a for loop with range(1, 11).
#       Multiply the number by the loop variable.
# ============================================

number = 7

# YOUR CODE HERE (Task 1):



# Expected output (for number = 7):
# Multiplication table for 7:
# 7 x 1  = 7
# 7 x 2  = 14
# 7 x 3  = 21
# 7 x 4  = 28
# 7 x 5  = 35
# 7 x 6  = 42
# 7 x 7  = 49
# 7 x 8  = 56
# 7 x 9  = 63
# 7 x 10 = 70


# ============================================
# --- TASK 2: Full Multiplication Grid (5x5) ---
# Print a formatted 5x5 multiplication table.
# The first row and first column should show the
# numbers 1-5 as headers.
#
# Hint: Use nested loops. The outer loop is the row,
#       the inner loop is the column.
#       Use f-strings with padding for alignment:
#       f"{value:4}" pads to 4 characters wide.
# ============================================

# YOUR CODE HERE (Task 2):



# Expected output:
#    X |   1   2   3   4   5
#   ---+--------------------
#    1 |   1   2   3   4   5
#    2 |   2   4   6   8  10
#    3 |   3   6   9  12  15
#    4 |   4   8  12  16  20
#    5 |   5  10  15  20  25


# ============================================
# --- TASK 3: Full 10x10 Multiplication Table ---
# Now make it a 10x10 table! Adjust the padding
# so the numbers line up properly (some are 3 digits).
#
# Hint: Use f"{value:4}" for 4-character-wide columns.
# ============================================

# YOUR CODE HERE (Task 3):



# Expected output:
#     X |   1   2   3   4   5   6   7   8   9  10
#    ---+----------------------------------------
#     1 |   1   2   3   4   5   6   7   8   9  10
#     2 |   2   4   6   8  10  12  14  16  18  20
#     ... (continue for rows 3-10)
#    10 |  10  20  30  40  50  60  70  80  90 100


# ============================================
# --- BONUS: Highlighted Diagonal ---
# Print the 10x10 table, but mark the "perfect squares"
# (where row == col) with square brackets.
# For example, 1 becomes [1], 4 becomes [4], 9 becomes [9].
#
# Hint: Inside the inner loop, check if row == col.
#       If yes, print f"[{product}]" instead.
# ============================================

# YOUR CODE HERE (Bonus):



# Expected output (partial):
#  [1]   2   3   4   5
#    2  [4]   6   8  10
#    3   6  [9]  12  15
#    4   8  12 [16]  20
#    5  10  15  20 [25]
