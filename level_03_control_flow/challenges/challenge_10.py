# ============================================
# Level 3 - Challenge 10: Command Menu (match/case)
# ============================================
#
# --- TASK 1: Simple Command System ---
# Build a command system using match/case.
# Given a command variable, handle these commands:
#
#   "help"    -> Print "Available commands: help, status, greet, quit"
#   "status"  -> Print "All systems running normally."
#   "greet"   -> Print "Hello! Welcome to the system."
#   "quit"    -> Print "Goodbye! Shutting down."
#   anything else -> Print "Unknown command: [command]. Type 'help'."
#
# Hint: Use match/case with _ as the catch-all.
#
# NOTE: Requires Python 3.10+
# ============================================

command = "status"

# YOUR CODE HERE (Task 1):



# Expected output (command = "status"):
# > status
# All systems running normally.

# Expected output (command = "foo"):
# > foo
# Unknown command: 'foo'. Type 'help' for a list of commands.


# ============================================
# --- TASK 2: Calculator with match/case ---
# Build a calculator that uses match/case for the
# operator. Given num1, num2, and operator variables:
#
#   "+"  -> addition
#   "-"  -> subtraction
#   "*"  -> multiplication
#   "/"  -> division (handle division by zero!)
#   "%"  -> modulo (remainder)
#   "**" -> exponentiation (power)
#   anything else -> "Invalid operator"
#
# Display the result with 2 decimal places.
#
# Hint: For division, check if num2 is 0 before dividing.
# ============================================

num1 = 15
num2 = 4
operator = "**"

# YOUR CODE HERE (Task 2):



# Expected output (num1=15, num2=4, operator="**"):
# 15 ** 4 = 50625.00

# Expected output (num1=10, num2=0, operator="/"):
# Error: Cannot divide by zero!

# Expected output (num1=10, num2=3, operator="%"):
# 10 % 3 = 1.00


# ============================================
# --- TASK 3: Day Planner ---
# Given a day of the week, use match/case to print
# a schedule. Use | to group days that share activities:
#
#   Monday, Wednesday, Friday -> "Gym day! Workout at 7 AM."
#   Tuesday, Thursday         -> "Study day! Library at 9 AM."
#   Saturday                  -> "Fun day! Movies at 2 PM."
#   Sunday                    -> "Rest day! Sleep in."
#   anything else             -> "Not a valid day."
#
# Hint: Use | to combine patterns:
#       case "Monday" | "Wednesday" | "Friday":
# ============================================

day = "Wednesday"

# YOUR CODE HERE (Task 3):



# Expected output (day = "Wednesday"):
# Wednesday -> Gym day! Workout at 7 AM.

# Expected output (day = "Sunday"):
# Sunday -> Rest day! Sleep in.


# ============================================
# --- BONUS: Multi-level Menu ---
# Build a two-level menu using match/case:
#
# Level 1 - Category:
#   "a" -> Animals
#   "b" -> Colors
#   "c" -> Numbers
#
# Level 2 - Within each category, match a sub-choice:
#   Animals: "1" -> Dog, "2" -> Cat, "3" -> Bird
#   Colors: "1" -> Red, "2" -> Blue, "3" -> Green
#   Numbers: "1" -> One, "2" -> Two, "3" -> Three
#
# Hint: Use a match/case inside another match/case.
# ============================================

category = "b"
sub_choice = "2"

# YOUR CODE HERE (Bonus):



# Expected output (category="b", sub_choice="2"):
# Category: Colors
# Selection: Blue
