# ============================================
# Level 4 - Challenge 6: Common & Unique Finder
# ============================================
#
# Use sets to find what two lists have in common and
# what's unique to each one. Sets are perfect for this!
#
# --- TASK 1: Create Two Lists ---
# Create these two lists:
#   list_a = ["python", "java", "javascript", "c++", "ruby", "go"]
#   list_b = ["javascript", "swift", "python", "kotlin", "go", "rust"]
#
# These represent programming languages known by two different developers.
# Print both lists.
#
# --- TASK 2: Find Common Items ---
# Convert both lists to sets and find the languages they BOTH know.
# Use the & operator or .intersection() method.
# Print: "Both know: {'python', 'javascript', 'go'}"
#
# --- TASK 3: Find ALL Unique Languages ---
# Find every unique language across both lists combined.
# Use the | operator or .union() method.
# Print all unique languages.
#
# --- TASK 4: Find Exclusive Items ---
# Find languages that ONLY developer A knows (not B).
# Find languages that ONLY developer B knows (not A).
# Use the - operator or .difference() method.
# Print both results.
#
# --- TASK 5: Find Languages Known by Only One Developer ---
# Find languages known by A or B, but NOT both.
# Use the ^ operator or .symmetric_difference() method.
# Print the result.
#
# --- TASK 6: Comparison ---
# Print a summary:
# "Developer A knows X languages"
# "Developer B knows Y languages"
# "They share Z languages in common"
# "Together they know W unique languages"
#
# Hint: Sets have powerful built-in operators:
#   & = intersection (both), | = union (all),
#   - = difference (only in one), ^ = symmetric difference (not shared)
# ============================================

# YOUR CODE HERE (Task 1):



# YOUR CODE HERE (Task 2):



# YOUR CODE HERE (Task 3):



# YOUR CODE HERE (Task 4):



# YOUR CODE HERE (Task 5):



# YOUR CODE HERE (Task 6):



# Expected output example:
# Developer A: ['python', 'java', 'javascript', 'c++', 'ruby', 'go']
# Developer B: ['javascript', 'swift', 'python', 'kotlin', 'go', 'rust']
#
# Languages BOTH know: {'python', 'javascript', 'go'}
#
# ALL unique languages: {'python', 'java', 'javascript', 'c++', 'ruby', 'go', 'swift', 'kotlin', 'rust'}
#
# Only A knows: {'java', 'c++', 'ruby'}
# Only B knows: {'swift', 'kotlin', 'rust'}
#
# Known by only one developer: {'java', 'c++', 'ruby', 'swift', 'kotlin', 'rust'}
#
# --- Summary ---
# Developer A knows 6 languages
# Developer B knows 6 languages
# They share 3 languages in common
# Together they know 9 unique languages
