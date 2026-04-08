# ============================================
# Level 4 - Challenge 3: Manual Min/Max Finder
# ============================================
#
# Find the largest and smallest numbers in a list
# WITHOUT using the built-in min() or max() functions!
# This teaches you the logic behind what those functions do.
#
# --- TASK 1: Find the Largest ---
# Given this list:
#   numbers = [34, 7, 23, 89, 12, 56, 2, 78, 45, 91, 18]
#
# Write a loop that finds the largest number.
# Strategy: Start by assuming the first number is the largest.
# Then check each number -- if it's bigger, it becomes the new largest.
#
# Print the result. (It should be 91.)
#
# --- TASK 2: Find the Smallest ---
# Using the same list, write a loop to find the smallest number.
# Same strategy but check if the number is SMALLER.
#
# Print the result. (It should be 2.)
#
# --- TASK 3: Find BOTH and their positions ---
# Now find the largest AND smallest AND their index positions.
# Print like: "Largest: 91 at index 9"
#             "Smallest: 2 at index 6"
#
# Hint: Use enumerate() to get both the index and value!
#
# --- TASK 4: Verify your answers ---
# Use the real min() and max() to verify your answers match.
# Print a comparison.
#
# --- BONUS: Second Largest ---
# Find the second largest number in the list (not the biggest,
# but the next one down). There are several ways to do this!
#
# Hint for Task 1: Start with largest = numbers[0], then
# loop through the rest. For each number, if it's bigger
# than 'largest', update 'largest' to that number.
# ============================================

numbers = [34, 7, 23, 89, 12, 56, 2, 78, 45, 91, 18]
print(f"Numbers: {numbers}")

# YOUR CODE HERE (Task 1 - Find Largest):



# YOUR CODE HERE (Task 2 - Find Smallest):



# YOUR CODE HERE (Task 3 - With Positions):



# YOUR CODE HERE (Task 4 - Verify):



# YOUR CODE HERE (Bonus - Second Largest):



# Expected output example:
# Numbers: [34, 7, 23, 89, 12, 56, 2, 78, 45, 91, 18]
#
# Largest number: 91
# Smallest number: 2
#
# Largest: 91 at index 9
# Smallest: 2 at index 6
#
# Verification:
#   My largest: 91, max() says: 91 -- Match!
#   My smallest: 2, min() says: 2 -- Match!
#
# Second largest: 89
