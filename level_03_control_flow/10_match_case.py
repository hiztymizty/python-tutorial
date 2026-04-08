# ============================================
# Level 3 - Lesson 10: Match / Case
# ============================================
# Real-life analogy: A VENDING MACHINE.
# You press a number and the machine gives you a specific item:
#   Press A1 -> you get a candy bar
#   Press A2 -> you get chips
#   Press A3 -> you get a drink
#   Press anything else -> "Invalid selection"
#
# match/case works the same way: Python looks at a value
# and picks the matching case, like a vending machine picking
# the right item for the button you pressed.
#
# What you'll learn:
# - The match/case statement (Python 3.10+)
# - Basic pattern matching
# - The wildcard pattern _ (the "catch-all")
# - Combining multiple patterns with |
# - When to use match vs if/elif
#
# NOTE: This feature requires Python 3.10 or newer!
# Check your version: python --version
# ============================================


# --- THE CODE ---

# ============================================================
# BASIC MATCH/CASE
# ============================================================
print("=" * 50)
print("BASIC MATCH/CASE")
print("=" * 50)

# ---- Simple example: day of the week ----
print("\n--- Day of the week ---")

day = "Monday"

match day:
    case "Monday":
        print("Start of the work week!")
    case "Tuesday":
        print("It's taco Tuesday!")
    case "Wednesday":
        print("Halfway through the week!")
    case "Thursday":
        print("Almost Friday!")
    case "Friday":
        print("TGIF! Weekend is coming!")
    case "Saturday":
        print("Weekend! Time to relax.")
    case "Sunday":
        print("Rest day. Get ready for Monday.")

# How it works:
# 1. Python looks at the value of 'day' ("Monday")
# 2. It checks each 'case' from top to bottom
# 3. When it finds a match, it runs THAT block of code
# 4. Then it's done -- it does NOT check the remaining cases


# ---- The wildcard pattern _ (catch-all) ----
print("\n--- Wildcard pattern _ ---")

# What if the value doesn't match ANY case?
# Use _ (underscore) as a catch-all -- like "else" in if/elif/else

status_code = 404

match status_code:
    case 200:
        print("OK -- everything is fine!")
    case 301:
        print("Moved -- the page has a new address.")
    case 404:
        print("Not Found -- the page doesn't exist!")
    case 500:
        print("Server Error -- something broke on the server!")
    case _:
        print(f"Unknown status code: {status_code}")

# The _ pattern matches ANYTHING that wasn't caught above.
# It's like the "default" option on a vending machine:
# "If none of the buttons matched, display an error."

# IMPORTANT: _ must be the LAST case!
# (Just like 'else' must be the last in if/elif/else)


# ============================================================
# COMBINING PATTERNS WITH |
# ============================================================
print("\n" + "=" * 50)
print("COMBINING PATTERNS WITH |")
print("=" * 50)

# You can match MULTIPLE values in one case using | (OR)

print("\n--- Weekend or weekday? ---")

day = "Saturday"

match day:
    case "Monday" | "Tuesday" | "Wednesday" | "Thursday" | "Friday":
        print(f"{day} is a weekday. Time to work!")
    case "Saturday" | "Sunday":
        print(f"{day} is the weekend! Time to relax!")
    case _:
        print(f"'{day}' is not a valid day.")

# The | symbol means "or" -- match this OR that OR that.
# Think of it like pressing any of several buttons on the
# vending machine that all give you the same type of drink.


# ============================================================
# PRACTICAL EXAMPLES
# ============================================================
print("\n" + "=" * 50)
print("PRACTICAL EXAMPLES")
print("=" * 50)

# ---- Vending machine ----
print("\n--- Vending machine ---")

selection = "A2"

print(f"You pressed: {selection}")
match selection:
    case "A1":
        print("Dispensing: Candy Bar ($1.50)")
    case "A2":
        print("Dispensing: Potato Chips ($2.00)")
    case "A3":
        print("Dispensing: Granola Bar ($1.75)")
    case "B1":
        print("Dispensing: Water ($1.00)")
    case "B2":
        print("Dispensing: Soda ($1.50)")
    case "B3":
        print("Dispensing: Juice ($2.25)")
    case _:
        print("Invalid selection. Please try again.")


# ---- Simple command handler ----
print("\n--- Command handler ---")

command = "save"

match command:
    case "open":
        print("Opening file...")
    case "save":
        print("Saving file...")
    case "close":
        print("Closing file...")
    case "quit" | "exit":
        print("Goodbye!")
    case _:
        print(f"Unknown command: '{command}'")


# ---- Grade system ----
print("\n--- Grade system ---")

grade = "B"

match grade:
    case "A":
        print("Excellent! Top of the class!")
    case "B":
        print("Great work! Above average!")
    case "C":
        print("Good. You passed!")
    case "D":
        print("Below average. Study harder next time.")
    case "F":
        print("Failed. Please see the instructor.")
    case _:
        print(f"'{grade}' is not a valid grade.")


# ---- Calculator operation ----
print("\n--- Calculator operation ---")

num1 = 20
num2 = 4
operator = "/"

match operator:
    case "+":
        result = num1 + num2
        print(f"{num1} + {num2} = {result}")
    case "-":
        result = num1 - num2
        print(f"{num1} - {num2} = {result}")
    case "*":
        result = num1 * num2
        print(f"{num1} * {num2} = {result}")
    case "/":
        if num2 != 0:
            result = num1 / num2
            print(f"{num1} / {num2} = {result}")
        else:
            print("Error: Cannot divide by zero!")
    case _:
        print(f"Unknown operator: '{operator}'")


# ---- Season detector ----
print("\n--- Season from month ---")

month = "October"

match month.lower():
    case "december" | "january" | "february":
        print(f"{month} -> Winter")
    case "march" | "april" | "may":
        print(f"{month} -> Spring")
    case "june" | "july" | "august":
        print(f"{month} -> Summer")
    case "september" | "october" | "november":
        print(f"{month} -> Fall")
    case _:
        print(f"'{month}' is not a valid month.")


# ============================================================
# MATCH VS IF/ELIF -- WHEN TO USE WHICH?
# ============================================================
print("\n" + "=" * 50)
print("MATCH VS IF/ELIF")
print("=" * 50)

# Use match/case when:
#   - You're comparing ONE value against several SPECIFIC options
#   - Like a menu, a command, a status code, a day of the week
#   - The comparison is "equals" (not <, >, <=, >=)

# Use if/elif when:
#   - You need range checks (age > 18, price < 50)
#   - You need complex conditions (age > 18 AND has_ticket)
#   - You need to compare DIFFERENT variables in each condition

# EXAMPLE: Match is cleaner here
print("\n--- Match is cleaner here ---")
color = "red"

# With match:
match color:
    case "red":
        print("Stop!")
    case "yellow":
        print("Caution!")
    case "green":
        print("Go!")

# The same thing with if/elif (works fine, but match reads better):
# if color == "red":
#     print("Stop!")
# elif color == "yellow":
#     print("Caution!")
# elif color == "green":
#     print("Go!")

# EXAMPLE: if/elif is better here
print("\n--- if/elif is better here ---")
temperature = 75

# if/elif handles ranges well:
if temperature > 90:
    print("It's hot!")
elif temperature > 70:
    print("It's nice out!")  # This one runs
elif temperature > 50:
    print("It's cool.")
else:
    print("It's cold!")

# You CANNOT do ranges in match/case (this would NOT work):
# match temperature:
#     case > 90:       <-- SYNTAX ERROR! match needs exact values
#         print("Hot")


# ============================================================
# MATCH WITH VARIABLES (Guard Clauses)
# ============================================================
print("\n" + "=" * 50)
print("MATCH WITH GUARD CLAUSES (if)")
print("=" * 50)

# You can add an 'if' condition to a case for extra checking.
# This is called a "guard clause."

print("\n--- HTTP status with guards ---")

status = 200
method = "GET"

match status:
    case 200 if method == "GET":
        print("GET request successful -- here's your data!")
    case 200 if method == "POST":
        print("POST request successful -- data saved!")
    case 200:
        print("Request successful!")
    case 404:
        print("Not found!")
    case _:
        print(f"Status: {status}")

# The guard (if method == "GET") adds an extra condition to the match.
# Case 200 matches, but only if the guard is also True.


# --- WHAT JUST HAPPENED? ---
# match value:
#     case pattern1:
#         code for pattern1
#     case pattern2:
#         code for pattern2
#     case _:
#         code if nothing else matched
#
# 1. Python evaluates the value after 'match'
# 2. It checks each 'case' pattern from top to bottom
# 3. The FIRST matching case runs its code block
# 4. Only ONE case runs (unlike some other languages)
# 5. The _ wildcard matches anything -- it's the "catch-all"
# 6. If no case matches and there's no _, nothing happens
#
# The | (pipe) combines patterns: case "a" | "b" | "c"
# means "match if the value is a OR b OR c"
#
# Guard clauses add conditions: case 200 if method == "GET"
# means "match 200 only if method is also GET"


# --- KEY TAKEAWAYS ---
# 1. match/case was added in Python 3.10 (you need 3.10+)
# 2. It compares ONE value against many specific patterns
# 3. Use _ as the wildcard (catch-all) -- like 'else'
# 4. Use | to combine patterns: case "a" | "b" | "c"
# 5. Only the FIRST matching case runs
# 6. Use match for exact value matching (menus, commands, codes)
# 7. Use if/elif for ranges, complex conditions, and older Python
# 8. Guard clauses (case X if condition) add extra filtering
# 9. match/case is cleaner and more readable for menu-style logic


# --- TRY IT YOURSELF ---
# Challenge 1: Create a match/case that takes a month number (1-12)
#              and prints the month name. Use _ for invalid numbers.
#
# Challenge 2: Build a simple "rock, paper, scissors" game using
#              match/case. (Just match the player's choice and print
#              what happens.)
#
# Challenge 3: Create a match/case for a restaurant menu. Match
#              item numbers to dishes and print the dish name and price.
#              Use | to group similar items (e.g., all drinks together).
