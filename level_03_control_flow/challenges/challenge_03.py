# ============================================
# Level 3 - Challenge 3: Login Checker
# ============================================
#
# --- TASK: Build a Login Checker ---
# Create a simple login system that checks both
# a username AND a password.
#
# The correct credentials are:
#   Username: "admin"
#   Password: "secret123"
#
# Rules:
#   1. If BOTH username and password are correct -> "Login successful!"
#   2. If the username is wrong -> "Username not found."
#   3. If the username is right but password is wrong -> "Incorrect password."
#
# Create variables for the user's input and use if/elif/else
# with logical operators (and, or, not) to check them.
#
# Hint: Use 'and' to check multiple conditions at once.
#       Example: if condition1 and condition2:
# ============================================

# The correct credentials (do not change these)
correct_username = "admin"
correct_password = "secret123"

# YOUR CODE HERE:
# Create variables for the user's attempted login:
# entered_username = ???
# entered_password = ???

# Then write the if/elif/else logic:



# Expected output example (correct login):
# Entered username: admin
# Entered password: secret123
# Login successful! Welcome, admin!

# Expected output example (wrong password):
# Entered username: admin
# Entered password: wrongpass
# Incorrect password. Please try again.

# Expected output example (wrong username):
# Entered username: user99
# Entered password: secret123
# Username not found. Do you have an account?


# ============================================
# --- BONUS: Account lockout ---
# Add a 'failed_attempts' variable.
# If failed_attempts >= 3, print "Account locked!"
# and don't even check the username/password.
#
# Hint: Check the lockout condition FIRST, before
#       checking the username and password.
# ============================================

# YOUR CODE HERE (Bonus):



# Expected output example (locked):
# Failed attempts: 3
# Account locked! Please contact support.
