# ============================================
# Level 3 - Lesson 2: if, elif, else
# ============================================
# Real-life analogy: Think of a traffic signal.
# - GREEN light  -> Go!  (if condition is True -> run this code)
# - YELLOW light -> Wait, check again (elif -> check another condition)
# - RED light    -> Stop! (else -> do this when nothing else matched)
#
# What you'll learn:
# - The if statement
# - The elif statement (else if)
# - The else statement
# - Why indentation matters
# - Multiple real-world examples
# ============================================


# --- THE CODE ---

# ---- Basic if statement ----
# "IF this is true, do something"
print("--- Basic if statement ---")

temperature = 35

if temperature > 30:
    print("It's hot outside! Stay hydrated!")
    # ^ This line is INDENTED (4 spaces). That's how Python knows
    #   this line belongs to the if statement.

print("This always prints, no matter what.")
# ^ This line is NOT indented, so it runs regardless.


# ---- if / else ----
# "IF this is true, do A. OTHERWISE, do B."
print("\n--- if / else ---")

age = 15

if age >= 18:
    print("You can vote!")
else:
    print("You're too young to vote.")
    print(f"Wait {18 - age} more year(s).")


# ---- if / elif / else ----
# "Check multiple conditions, one at a time."
print("\n--- if / elif / else ---")

score = 85

if score >= 90:
    print("Grade: A -- Excellent!")
elif score >= 80:
    print("Grade: B -- Great job!")
elif score >= 70:
    print("Grade: C -- Not bad!")
elif score >= 60:
    print("Grade: D -- You passed, barely.")
else:
    print("Grade: F -- You need to study more.")

# Python checks from top to bottom:
# Is 85 >= 90? No -> skip
# Is 85 >= 80? YES -> print "Grade: B" and STOP checking
# (It doesn't check 70 or 60 because it already found a match)


# ---- Multiple examples ----

# Example 1: Weather advisor
print("\n--- Example: Weather Advisor ---")
weather = "rainy"

if weather == "sunny":
    print("Wear sunglasses!")
elif weather == "rainy":
    print("Bring an umbrella!")
elif weather == "snowy":
    print("Wear a warm coat!")
else:
    print("Check the forecast, just in case.")


# Example 2: Age group classifier
print("\n--- Example: Age Group ---")
age = 25

if age < 0:
    print("That's not a valid age!")
elif age < 13:
    print("You are a child.")
elif age < 18:
    print("You are a teenager.")
elif age < 65:
    print("You are an adult.")
else:
    print("You are a senior.")


# Example 3: Number checker
print("\n--- Example: Number Checker ---")
number = -7

if number > 0:
    print(f"{number} is positive.")
elif number < 0:
    print(f"{number} is negative.")
else:
    print(f"{number} is zero.")


# Example 4: Time of day greeter
print("\n--- Example: Time of Day ---")
hour = 14  # 24-hour format (2 PM)

if hour < 12:
    print("Good morning!")
elif hour < 17:
    print("Good afternoon!")
elif hour < 21:
    print("Good evening!")
else:
    print("Good night!")


# ---- INDENTATION MATTERS! ----
print("\n--- Indentation matters! ---")

# Python uses indentation (spaces at the start of a line) to know
# which code belongs to which if/elif/else block.
# Always use 4 spaces (or press Tab, which most editors convert to 4 spaces).

x = 10

if x > 5:
    print("x is greater than 5")    # This is INSIDE the if block
    print("Still inside the if!")    # This is ALSO inside the if block
print("This is OUTSIDE the if")     # This ALWAYS runs

# WRONG (will cause an error):
# if x > 5:
# print("This will crash!")  # Not indented! Python will throw an IndentationError


# ---- Only one block runs ----
print("\n--- Only one block runs ---")

value = 15

# Even though BOTH conditions below are true, only the FIRST match runs:
if value > 10:
    print("Greater than 10")   # This runs (first match)
elif value > 5:
    print("Greater than 5")    # This is ALSO true, but it's SKIPPED
else:
    print("5 or less")         # This is skipped too

# If you need to check ALL conditions independently, use separate if statements:
print("\nUsing separate if statements:")
if value > 10:
    print("Greater than 10")   # This runs
if value > 5:
    print("Greater than 5")    # This ALSO runs (separate if, not elif)


# --- WHAT JUST HAPPENED? ---
# Line by line for the grade example:
# 1. score = 85           -> We set the score to 85
# 2. if score >= 90:      -> Is 85 >= 90? No. Skip this block.
# 3. elif score >= 80:    -> Is 85 >= 80? Yes! Run the next indented line.
# 4.     print("Grade: B") -> This prints because the condition was True.
# 5. elif score >= 70:    -> SKIPPED. We already found a match above.
# 6. elif score >= 60:    -> SKIPPED. We already found a match above.
# 7. else:                -> SKIPPED. We already found a match above.


# --- KEY TAKEAWAYS ---
# 1. "if" checks a condition. If True, the indented code runs.
# 2. "elif" (else if) checks another condition if the previous ones were False.
# 3. "else" runs when NO previous condition was True. It's the default/fallback.
# 4. Python checks conditions from top to bottom and STOPS at the first True one.
# 5. INDENTATION is critical. Use 4 spaces to show code belongs to a block.
# 6. Don't forget the COLON (:) at the end of if, elif, and else lines!
# 7. Use separate "if" statements (not elif) when you need to check ALL conditions.


# --- TRY IT YOURSELF ---
# Challenge 1: Write a program that takes a number and prints whether
#              it is even or odd (Hint: use the % modulo operator).
#
# Challenge 2: Create a movie rating system:
#              "G" -> "Suitable for all ages"
#              "PG" -> "Parental guidance suggested"
#              "R" -> "Restricted - 17+ only"
#              Anything else -> "Unknown rating"
#
# Challenge 3: Write a program that checks if a year is a leap year.
#              (A year is a leap year if divisible by 4, except century
#              years must be divisible by 400.)
