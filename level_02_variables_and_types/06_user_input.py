# ============================================
# Level 2 - Lesson 6: User Input
# ============================================
# Real-life analogy: Getting user input is like having a
# CONVERSATION with your program.
#
# Up until now, your programs have been like a TV -- they
# just show stuff. With input(), your programs become like
# a conversation -- they ASK questions and RESPOND to your
# answers. The program pauses, waits for you to type, and
# then uses what you typed.
#
# What you'll learn:
# - The input() function
# - input() always returns a string
# - Converting input to numbers
# - Building interactive programs
# ============================================


# --- THE CODE ---

# Basic input -- asking a simple question
print("--- Basic input ---")
name = input("What is your name? ")
print("Hello,", name + "!")

# IMPORTANT: input() ALWAYS returns a string!
print("\n--- input() returns a string ---")
age_str = input("How old are you? ")
print("You entered:", age_str)
print("Type:", type(age_str))   # <class 'str'> -- always a string!

# To do math, you MUST convert the input to a number
age = int(age_str)
print("Next year you'll be:", age + 1)

# Converting input to numbers
print("\n--- Converting input to numbers ---")
# For whole numbers, use int()
num_pets = int(input("How many pets do you have? "))
print("Wow,", num_pets, "pets!")

# For decimal numbers, use float()
height = float(input("How tall are you in feet (e.g., 5.8)? "))
print("Height:", height, "feet")

# Building an interactive program -- a simple greeter
print("\n--- Interactive greeter ---")
print("=" * 40)
print("  Welcome to the Greeter Program!")
print("=" * 40)

first = input("What's your first name? ")
last = input("What's your last name? ")
birth_year = int(input("What year were you born? "))
city = input("What city do you live in? ")

current_year = 2026
approximate_age = current_year - birth_year

print("\n--- Here's what I know about you ---")
print(f"Name: {first} {last}")
print(f"Approximate age: {approximate_age}")
print(f"City: {city}")
print(f"Hello, {first} from {city}!")

# A mini calculator
print("\n--- Mini calculator ---")
print("Let's do some math!")
num1 = float(input("Enter the first number: "))
num2 = float(input("Enter the second number: "))

print(f"\n{num1} + {num2} = {num1 + num2}")
print(f"{num1} - {num2} = {num1 - num2}")
print(f"{num1} * {num2} = {num1 * num2}")

# Be careful with division by zero!
if num2 != 0:
    print(f"{num1} / {num2} = {num1 / num2}")
else:
    print("Can't divide by zero!")

# Getting multiple pieces of info
print("\n--- Building a story ---")
animal = input("Name an animal: ")
food = input("Name a food: ")
number = input("Pick a number: ")
adjective = input("Describe something (adjective): ")

story = f"Once upon a time, {number} {adjective} {animal}s went to the store to buy {food}."
print("\nYour story:")
print(story)


# --- WHAT JUST HAPPENED? ---
#
# name = input("What is your name? ")
#   - input() displays the message "What is your name? " on screen.
#   - The program PAUSES and waits for you to type something.
#   - When you press Enter, whatever you typed is stored in 'name' as a STRING.
#   - Even if you type a number, it's stored as text!
#
# age_str = input("How old are you? ")
#   - If you type "25", age_str is the STRING "25", not the number 25.
#   - You can't do math with it: "25" + 1 would cause an error.
#   - That's why we need: age = int(age_str) to convert it.
#
# num_pets = int(input("How many pets do you have? "))
#   - This is a common shortcut: input() gets the string, and int()
#     converts it to a number, all in one line.
#   - Python works from the INSIDE out:
#     1. input() runs first, gets a string like "3"
#     2. int() converts "3" to the number 3
#     3. The number 3 is stored in num_pets
#
# height = float(input("..."))
#   - Same idea, but float() allows decimal numbers.
#   - Use int() for whole numbers, float() for decimals.
#
# if num2 != 0:
#   - This is a sneak peek at IF STATEMENTS (Level 3).
#   - It checks if num2 is not zero before dividing.
#   - Dividing by zero would crash the program!


# --- KEY TAKEAWAYS ---
# 1. input("prompt") displays a message and waits for the user to type.
# 2. input() ALWAYS returns a string, even if the user types a number.
# 3. Convert to int with: int(input("..."))
# 4. Convert to float with: float(input("..."))
# 5. You can chain input() with conversion in one line.
# 6. Always think about what could go wrong (e.g., user types letters
#    when you expect a number -- this would crash the program).
# 7. Interactive programs are more engaging and useful than static ones!


# --- TRY IT YOURSELF ---
# Challenge 1: Ask the user for their name and favorite color,
#              then print: "[name]'s favorite color is [color]!"
#
# Challenge 2: Ask for two numbers and print their sum, difference,
#              product, and quotient.
#
# Challenge 3: Build a "Mad Libs" game! Ask the user for a noun, verb,
#              adjective, and place, then build a funny sentence.
