# ============================================
# Level 3 - Challenge 7: Password Retry System
# ============================================
#
# --- TASK: Build a Password Retry System ---
# Create a system that:
#   1. Has a correct password stored in a variable
#   2. Gives the user 3 attempts to guess it
#   3. After each wrong guess, tells them how many
#      attempts they have left
#   4. If they get it right, print "Access granted!"
#   5. If they use all 3 attempts, print "Account locked!"
#
# Since we can't use real input() in a challenge file,
# simulate it with a list of guesses.
#
# Hint: Use a while loop with a counter.
#       The loop should stop when either:
#       - The password is correct (break)
#       - They run out of attempts (counter reaches max)
# ============================================

correct_password = "python123"

# Simulated user guesses (change these to test!)
guesses = ["hello", "password", "python123"]

# YOUR CODE HERE:



# Expected output (guesses = ["hello", "password", "python123"]):
# Attempt 1/3: hello
#   Wrong password! 2 attempts remaining.
# Attempt 2/3: password
#   Wrong password! 1 attempts remaining.
# Attempt 3/3: python123
#   Access granted! Welcome!

# Expected output (guesses = ["wrong1", "wrong2", "wrong3"]):
# Attempt 1/3: wrong1
#   Wrong password! 2 attempts remaining.
# Attempt 2/3: wrong2
#   Wrong password! 1 attempts remaining.
# Attempt 3/3: wrong3
#   Wrong password! 0 attempts remaining.
#   Account locked! Too many failed attempts.


# ============================================
# --- BONUS: Add password strength feedback ---
# Before the retry system, check if the correct_password
# is strong enough:
#   - At least 8 characters long
#   - Contains at least one digit (0-9)
# If not, print a warning.
#
# Hint: To check for a digit, loop through the password:
#   has_digit = False
#   for char in password:
#       if char.isdigit():
#           has_digit = True
# ============================================

# YOUR CODE HERE (Bonus):



# Expected output:
# Password strength check:
#   Length: 9 characters (OK)
#   Contains digit: Yes (OK)
#   Password is strong!
