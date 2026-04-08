# ============================================
# Level 3 - Challenge 5: Loop and Filter
# ============================================
#
# --- TASK 1: Filter Even Numbers ---
# Given the list below, loop through it and print
# ONLY the even numbers.
#
# Hint: A number is even if number % 2 == 0
# ============================================

numbers = [3, 7, 12, 18, 5, 21, 44, 9, 30, 15, 8, 2]

# YOUR CODE HERE (Task 1):



# Expected output:
# Even numbers:
# 12
# 18
# 44
# 30
# 8
# 2


# ============================================
# --- TASK 2: Filter Long Words ---
# Given the list of words below, loop through it
# and print only the words that have MORE than
# 5 characters.
#
# Hint: Use len(word) to get the length of a string.
# ============================================

words = ["cat", "elephant", "dog", "butterfly", "ant", "giraffe", "bee", "dolphin"]

# YOUR CODE HERE (Task 2):



# Expected output:
# Long words (more than 5 characters):
# elephant
# butterfly
# giraffe
# dolphin


# ============================================
# --- TASK 3: Passing Grades ---
# Given a list of student scores, loop through and
# print each score along with "PASS" or "FAIL".
# A passing score is 60 or above.
# Also count how many passed and how many failed.
#
# Hint: Use an if/else inside the for loop.
#       Use counter variables (start at 0, add 1 each time).
# ============================================

scores = [85, 42, 91, 58, 73, 36, 95, 61, 55, 78]

# YOUR CODE HERE (Task 3):



# Expected output:
# Score: 85 -> PASS
# Score: 42 -> FAIL
# Score: 91 -> PASS
# Score: 58 -> FAIL
# Score: 73 -> PASS
# Score: 36 -> FAIL
# Score: 95 -> PASS
# Score: 61 -> PASS
# Score: 55 -> FAIL
# Score: 78 -> PASS
#
# Passed: 6
# Failed: 4


# ============================================
# --- BONUS: Build a new filtered list ---
# Loop through 'numbers' and create a NEW list
# that contains only numbers greater than 10.
# Print the new list at the end.
#
# Hint: Start with an empty list: big_numbers = []
#       Use .append() to add items: big_numbers.append(num)
# ============================================

# YOUR CODE HERE (Bonus):



# Expected output:
# Numbers greater than 10: [12, 18, 21, 44, 30, 15]
