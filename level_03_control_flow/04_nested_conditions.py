# ============================================
# Level 3 - Lesson 4: Nested Conditions
# ============================================
# Real-life analogy: Getting into a VIP section at a concert.
# First, the bouncer checks: "Do you have a ticket?" (outer if)
#   If YES -> "Is your ticket VIP?" (inner if)
#     If YES -> "Welcome to the VIP area!"
#     If NO  -> "Enjoy general admission."
#   If NO -> "Sorry, you can't enter."
# You only get to the second question if you pass the first one.
#
# What you'll learn:
# - Putting an if inside another if (nesting)
# - When to use nested conditions vs elif
# - Keeping nested code readable
# - Real-world examples: login system, ATM machine
# ============================================


# --- THE CODE ---

# ---- Basic nested if ----
print("--- Basic nested if ---")

has_ticket = True
is_vip = True

if has_ticket:
    print("You have a ticket. Let me check the type...")
    if is_vip:
        print("Welcome to the VIP area!")
    else:
        print("Enjoy general admission!")
else:
    print("Sorry, you need a ticket to enter.")

# Notice the indentation:
# - The outer if/else is at 0 spaces
# - The inner if/else is at 4 spaces (inside the outer if)
# - The code inside the inner if/else is at 8 spaces


# ---- Real-world example: Login System ----
print("\n--- Login System ---")

stored_username = "admin"
stored_password = "python123"

# Simulate user input (in a real program, you'd use input())
entered_username = "admin"
entered_password = "python123"

if entered_username == stored_username:
    print("Username correct! Checking password...")
    if entered_password == stored_password:
        print("Login successful! Welcome!")
    else:
        print("Wrong password. Try again.")
else:
    print("Username not found.")

# Why nested? Because there's no point checking the password
# if the username is already wrong.


# ---- Real-world example: ATM Machine ----
print("\n--- ATM Machine ---")

balance = 500
withdrawal_amount = 200
pin_correct = True

if pin_correct:
    print("PIN accepted.")
    if withdrawal_amount <= balance:
        balance = balance - withdrawal_amount
        print(f"Withdrew ${withdrawal_amount}.")
        print(f"Remaining balance: ${balance}")
        if balance < 100:
            print("Warning: Your balance is getting low!")
    else:
        print(f"Insufficient funds. Your balance is only ${balance}.")
else:
    print("Incorrect PIN. Card locked after 3 attempts.")


# ---- When to use nested vs elif ----
print("\n--- Nested vs elif ---")

# NESTED conditions: Use when the second check DEPENDS on the first.
# Example: Check if a number is positive FIRST, then check if it's even/odd.

number = 7

# Using NESTED (good here because even/odd only matters for non-negative):
print("Using nested:")
if number >= 0:
    if number % 2 == 0:
        print(f"{number} is positive and even")
    else:
        print(f"{number} is positive and odd")
else:
    print(f"{number} is negative")

# ELIF: Use when conditions are INDEPENDENT (checking different categories).
# Example: Checking a grade -- each grade is its own category.

print("\nUsing elif:")
score = 85
if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")      # This is a separate category, not a sub-check
elif score >= 70:
    print("Grade: C")
else:
    print("Grade: F")


# ---- Multiple levels of nesting ----
print("\n--- Deeper nesting ---")

# You CAN nest multiple levels deep, but try to keep it to 2-3 levels max.
# Deeper nesting becomes hard to read!

is_member = True
age = 25
has_coupon = True

if is_member:
    print("Member detected!")
    if age >= 18:
        print("Adult member.")
        if has_coupon:
            print("Coupon applied! You get 30% off!")
        else:
            print("No coupon. You get 10% member discount.")
    else:
        print("Junior member. You get 5% off.")
else:
    print("Not a member. No discounts.")


# ---- Keeping code readable: Refactoring deep nesting ----
print("\n--- Cleaner alternative to deep nesting ---")

# Instead of deeply nested code, you can sometimes combine conditions:

# DEEPLY NESTED (harder to read):
# if is_member:
#     if age >= 18:
#         if has_coupon:
#             print("30% off!")

# FLATTENED with 'and' (easier to read):
if is_member and age >= 18 and has_coupon:
    print("Flattened version: 30% off!")

# Both do the same thing! Use the version that's clearest.
# Rule of thumb: If you're going 3+ levels deep, look for ways to flatten.


# ---- Real-world example: Shipping Calculator ----
print("\n--- Shipping Calculator ---")

country = "US"
order_total = 75
is_prime_member = False

if country == "US":
    print("Shipping to the United States")
    if order_total >= 50:
        print("Free standard shipping!")
        if is_prime_member:
            print("Prime member: Free express shipping!")
        else:
            print("Upgrade to express for $5.99")
    else:
        print(f"Standard shipping: $7.99")
        print(f"Spend ${50 - order_total:.2f} more for free shipping!")
elif country == "CA":
    print("Shipping to Canada: $12.99")
else:
    print("International shipping: $24.99")


# ---- Real-world example: Restaurant order ----
print("\n--- Restaurant Order ---")

meal_type = "dinner"
is_vegetarian = True

if meal_type == "breakfast":
    if is_vegetarian:
        print("Veggie omelette - $8.99")
    else:
        print("Bacon and eggs - $9.99")
elif meal_type == "lunch":
    if is_vegetarian:
        print("Garden salad - $10.99")
    else:
        print("Chicken sandwich - $11.99")
elif meal_type == "dinner":
    if is_vegetarian:
        print("Pasta primavera - $14.99")
    else:
        print("Grilled steak - $19.99")
else:
    print("We're closed. Come back during meal hours!")


# --- WHAT JUST HAPPENED? ---
# In the login example:
# 1. First, we check: does the username match? (outer if)
# 2. Only IF the username is correct do we check the password (inner if)
# 3. If the username is wrong, we skip the password check entirely
# This is efficient -- no point checking the password for a wrong username!
#
# The indentation creates a visual "tree" showing which code belongs where:
# Level 0: if username matches
#   Level 1: if password matches
#     Level 2: print success
#   Level 1: else (wrong password)
# Level 0: else (wrong username)


# --- KEY TAKEAWAYS ---
# 1. Nested conditions = an if statement inside another if statement
# 2. Use nesting when the inner check DEPENDS on the outer check passing
# 3. Use elif when conditions are independent categories
# 4. Each level of nesting adds 4 more spaces of indentation
# 5. Try to limit nesting to 2-3 levels. Deeper = harder to read.
# 6. You can often replace deep nesting with "and" to flatten the code
# 7. Always ask: "Does check B only make sense after check A passes?"
#    If yes -> nest. If no -> use elif or separate if statements.


# --- TRY IT YOURSELF ---
# Challenge 1: Build a movie ticket system:
#              - First check if the movie is still showing
#              - Then check the viewer's age against the rating (G, PG, R)
#              - Then check if they want regular or 3D
#              - Print the appropriate ticket price
#
# Challenge 2: Rewrite this deeply nested code using "and":
#              if x > 0:
#                  if x < 100:
#                      if x % 2 == 0:
#                          print("Valid even number!")
#
# Challenge 3: Build a simple ATM that checks:
#              1. Is the PIN correct?
#              2. Is the account active?
#              3. Is there enough balance for the withdrawal?
