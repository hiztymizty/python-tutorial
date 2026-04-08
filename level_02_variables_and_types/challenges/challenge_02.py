# ============================================
# Level 2 - Challenge 2: String Manipulation
# ============================================
#
# --- TASK 1: String Basics ---
# Given the string: message = "Python is Amazing!"
#
# Print the following:
#   a) The first character
#   b) The last character
#   c) The length of the string
#   d) The string in all uppercase
#   e) The string in all lowercase
#   f) The word "Python" extracted using slicing
#   g) The word "Amazing" extracted using slicing
#
# Hint: Remember, indexing starts at 0!
# ============================================

message = "Python is Amazing!"

# YOUR CODE HERE (Task 1):



# Expected output:
# a) P
# b) !
# c) 18
# d) PYTHON IS AMAZING!
# e) python is amazing!
# f) Python
# g) Amazing


# ============================================
# --- TASK 2: Reverse a String ---
# Given the string: word = "programming"
#
# Print the string reversed.
#
# Hint: Think about slicing with a negative step.
# ============================================

word = "programming"

# YOUR CODE HERE (Task 2):



# Expected output:
# gnimmargorp


# ============================================
# --- TASK 3: Count Vowels ---
# Given the string: text = "Hello World Python Programming"
#
# Count how many times each vowel (a, e, i, o, u) appears.
# Use the .count() method and convert to lowercase first.
#
# Hint: Convert to lowercase first so you catch both
#       uppercase and lowercase vowels.
# ============================================

text = "Hello World Python Programming"

# YOUR CODE HERE (Task 3):



# Expected output:
# Text: "Hello World Python Programming"
# a: 1
# e: 1
# i: 1
# o: 4
# u: 0
# Total vowels: 7


# ============================================
# --- TASK 4: String Methods ---
# Given: messy = "   Hello,   Python   World!   "
#
# a) Strip the extra whitespace from both ends
# b) Replace "Python" with "Beautiful"
# c) Split the stripped string into a list of words
# d) Join the words back with " - " between them
#
# Hint: Chain operations or use intermediate variables.
# ============================================

messy = "   Hello,   Python   World!   "

# YOUR CODE HERE (Task 4):



# Expected output:
# a) "Hello,   Python   World!"
# b) "   Hello,   Beautiful   World!   "
# c) ['Hello,', 'Python', 'World!']
# d) "Hello, - Python - World!"


# ============================================
# --- BONUS TASK: Build an Email ---
# Given a first name, last name, and company, build
# a professional email address.
#
# first_name = "John"
# last_name = "Smith"
# company = "Acme Corp"
#
# Create: john.smith@acmecorp.com
# (all lowercase, no spaces in company name)
#
# Hint: Use .lower() and .replace()
# ============================================

first_name = "John"
last_name = "Smith"
company = "Acme Corp"

# YOUR CODE HERE (Bonus):



# Expected output:
# john.smith@acmecorp.com
