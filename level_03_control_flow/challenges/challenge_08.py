# ============================================
# Level 3 - Challenge 8: Search with Break
# ============================================
#
# --- TASK 1: Find the First Negative ---
# Given the list of numbers below, loop through and
# find the FIRST negative number. Print it and STOP
# searching (use break).
#
# Hint: Check if number < 0, then print and break.
# ============================================

numbers = [4, 8, 15, 16, 23, -7, 42, -3, 11]

# YOUR CODE HERE (Task 1):



# Expected output:
# Checking: 4
# Checking: 8
# Checking: 15
# Checking: 16
# Checking: 23
# Found first negative number: -7
# Search stopped!


# ============================================
# --- TASK 2: Search for a Name ---
# Given the guest list below, search for a specific
# name. If found, print their position (index + 1)
# and stop. If NOT found, print "Name not on the list."
#
# Hint: Use a boolean variable 'found' that starts as
#       False. Set it to True when you find the name.
#       After the loop, check 'found' to see if the
#       name was in the list.
# ============================================

guest_list = ["Alice", "Bob", "Charlie", "Diana", "Edward", "Fiona"]
search_name = "Diana"

# YOUR CODE HERE (Task 2):



# Expected output (searching for "Diana"):
# Searching for Diana...
# Checking: Alice
# Checking: Bob
# Checking: Charlie
# Found Diana at position 4!

# Expected output (searching for "Zoe"):
# Searching for Zoe...
# Checking: Alice
# Checking: Bob
# Checking: Charlie
# Checking: Diana
# Checking: Edward
# Checking: Fiona
# Zoe is not on the guest list.


# ============================================
# --- TASK 3: Find a Pair that Sums to Target ---
# Given the list of numbers below, find the FIRST
# pair of numbers that adds up to 20. Print the pair
# and stop searching.
#
# Hint: Use a nested loop. The outer loop picks the
#       first number, the inner loop picks the second.
#       Use a 'found' flag and break out of both loops.
# ============================================

values = [3, 7, 12, 8, 15, 5, 13]
target = 20

# YOUR CODE HERE (Task 3):



# Expected output:
# Looking for pairs that sum to 20...
# Found: 7 + 13 = 20
# Search complete!


# ============================================
# --- BONUS: Search with continue ---
# Loop through the numbers list from Task 1.
# Skip (continue) any number that is even.
# Print only the odd numbers.
# If you find an odd number greater than 20,
# print "Found big odd number!" and break.
# ============================================

# YOUR CODE HERE (Bonus):



# Expected output:
# Odd number: 15
# Odd number: 23
# Found big odd number: 23! Stopping search.
