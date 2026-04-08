# ============================================
# Level 1 Capstone: My Introduction Program
# ============================================
# This program prints a formatted self-introduction
# using all the techniques from Level 1:
#   - print() with strings and numbers
#   - sep and end parameters
#   - f-strings
#   - comments
#   - top-to-bottom execution
#
# Instructions:
#   Replace the placeholder values below with your
#   own information, then run the program!
# ============================================


# --- PERSONAL INFORMATION ---
# Store your info in variables so we can use f-strings later
name = "Alice Johnson"
age = 25
city = "Austin, Texas"
favorite_color = "blue"

# --- HOBBIES ---
# List your hobbies as separate strings (we'll print them with sep)
hobby_1 = "reading"
hobby_2 = "cooking"
hobby_3 = "hiking"

# --- FUN FACT ---
fun_fact = "I can solve a Rubik's cube in under 2 minutes!"


# ============================================
# --- PROGRAM OUTPUT ---
# ============================================

# Print a decorative header
print("=" * 50)
print("         MY INTRODUCTION PROGRAM")
print("=" * 50)

# Blank line for spacing
print()

# Print name using an f-string
print(f"Name: {name}")

# Print age and a future age calculation
print(f"Age: {age}")
print(f"In 10 years, I will be {age + 10}!")

print()

# Print city
print(f"I live in {city}.")

# Print favorite color using end to stay on the same line
print("My favorite color is ", end="")
print(f"{favorite_color}.")

print()

# Print hobbies using sep to put " | " between them
print("My hobbies: ", end="")
print(hobby_1, hobby_2, hobby_3, sep=" | ")

print()

# Print the fun fact
print(f"Fun fact: {fun_fact}")

print()

# Print a nice closing message and footer
print("Thank you for reading about me!")
print("=" * 50)


# ============================================
# Now it is YOUR turn!
#
# 1. Change the variables at the top to YOUR info
# 2. Add more hobbies if you like
# 3. Change the fun fact to something about YOU
# 4. Run the program and enjoy your creation!
#
# STRETCH GOALS:
# - Add a section for your favorite movies or books
# - Add a simple ASCII art drawing
# - Add a "goals" section about what you want to learn
# ============================================
