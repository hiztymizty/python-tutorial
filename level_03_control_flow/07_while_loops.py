# ============================================
# Level 3 - Lesson 7: while Loops
# ============================================
# Real-life analogy: An alarm clock.
# It keeps ringing WHILE you haven't pressed snooze. The moment you
# press snooze, the condition changes and it stops. A while loop
# keeps running as long as its condition stays True.
#
# What you'll learn:
# - Basic while loop syntax
# - Counter-controlled loops
# - Sentinel-controlled loops (waiting for specific input)
# - Infinite loops and how to avoid them
# - while True with break
# ============================================


# --- THE CODE ---

# ---- Basic while loop ----
print("--- Basic while loop ---")

count = 1

while count <= 5:
    print(f"  Count is: {count}")
    count = count + 1  # CRUCIAL! Without this, the loop never ends!

print(f"Loop ended. Count is now: {count}")

# How it works:
# Check: is 1 <= 5? Yes -> print 1, count becomes 2
# Check: is 2 <= 5? Yes -> print 2, count becomes 3
# Check: is 3 <= 5? Yes -> print 3, count becomes 4
# Check: is 4 <= 5? Yes -> print 4, count becomes 5
# Check: is 5 <= 5? Yes -> print 5, count becomes 6
# Check: is 6 <= 5? NO  -> stop the loop!


# ---- for vs while: When to use which? ----
print("\n--- for vs while ---")

# Use FOR when you know how many times to repeat:
print("for loop (know the count):")
for i in range(5):
    print(f"  Iteration {i}")

# Use WHILE when you DON'T know how many times -- you're waiting for something:
print("\nwhile loop (waiting for condition):")
total = 0
items_added = 0
prices = [4.99, 3.50, 7.25, 2.00, 8.99, 1.50]

# Keep adding items until we exceed $15
index = 0
while total < 15 and index < len(prices):
    total += prices[index]
    items_added += 1
    print(f"  Added ${prices[index]:.2f} -> Total: ${total:.2f}")
    index += 1

print(f"Added {items_added} items for a total of ${total:.2f}")


# ---- Counter-controlled while loop ----
print("\n--- Counter-controlled loop ---")

# When you use a counter variable to control the loop
countdown = 5

while countdown > 0:
    print(f"  {countdown}...")
    countdown -= 1  # Short for: countdown = countdown - 1

print("  Blastoff!")


# ---- Sentinel-controlled loop (waiting for specific input) ----
print("\n--- Sentinel-controlled loop ---")

# A "sentinel" is a special value that signals "stop."
# Example: Keep collecting scores until user enters -1

# (Simulating user input with a list)
user_inputs = [85, 92, 78, 95, -1]  # -1 is the sentinel
input_index = 0

scores = []
print("Enter scores (-1 to stop):")

current_input = user_inputs[input_index]
while current_input != -1:
    scores.append(current_input)
    print(f"  Added score: {current_input}")
    input_index += 1
    current_input = user_inputs[input_index]

if scores:
    average = sum(scores) / len(scores)
    print(f"Scores: {scores}")
    print(f"Average: {average:.1f}")


# ---- DANGER: Infinite loops! ----
print("\n--- Infinite loops (DANGER!) ---")

# An infinite loop happens when the condition NEVER becomes False.
# DON'T run this code! It would run forever:
#
# count = 1
# while count <= 5:
#     print(count)
#     # OOPS! We forgot to increment count!
#     # count is ALWAYS 1, so 1 <= 5 is ALWAYS True
#     # This loop never ends!
#
# If you accidentally create one, press Ctrl+C to stop the program!

# Common causes of infinite loops:
# 1. Forgetting to update the loop variable
# 2. Updating the variable in the wrong direction
# 3. Using the wrong comparison operator

# WRONG: This counts UP but checks DOWN
# x = 10
# while x > 0:
#     print(x)
#     x = x + 1  # Goes 11, 12, 13... never reaches 0!

# RIGHT: Count DOWN to reach 0
print("Correct countdown:")
x = 5
while x > 0:
    print(f"  {x}")
    x = x - 1  # Goes 4, 3, 2, 1, 0 -> stops!


# ---- while True with break ----
print("\n--- while True with break ---")

# Sometimes it's cleaner to create a loop that runs "forever"
# and use 'break' to exit when you're ready.

# Simulating a menu system:
menu_choices = ["1", "3", "2", "4"]  # Simulated user choices
choice_index = 0

while True:
    # Simulate getting user input
    choice = menu_choices[choice_index]
    choice_index += 1

    print(f"\n  Menu: 1=Play  2=Settings  3=Help  4=Quit")
    print(f"  You chose: {choice}")

    if choice == "1":
        print("  Starting game...")
    elif choice == "2":
        print("  Opening settings...")
    elif choice == "3":
        print("  Showing help...")
    elif choice == "4":
        print("  Goodbye!")
        break  # EXIT the loop!
    else:
        print("  Invalid choice. Try again.")

print("(Program ended)")


# ---- Practical examples ----

# Example 1: Doubling a number until it exceeds 1000
print("\n--- Doubling until > 1000 ---")
number = 1
doublings = 0

while number <= 1000:
    number *= 2  # Double it
    doublings += 1
    print(f"  Doubled to: {number}")

print(f"It took {doublings} doublings to exceed 1000")


# Example 2: Simple password retry system
print("\n--- Password retry system ---")
correct_password = "python123"
attempts = 0
max_attempts = 3

# Simulated password attempts
password_tries = ["wrong1", "wrong2", "python123"]
try_index = 0

while attempts < max_attempts:
    # Simulate user input
    entered = password_tries[try_index]
    try_index += 1
    attempts += 1

    print(f"  Attempt {attempts}: Entered '{entered}'")

    if entered == correct_password:
        print("  Access granted!")
        break
    else:
        remaining = max_attempts - attempts
        if remaining > 0:
            print(f"  Wrong password. {remaining} attempt(s) remaining.")
        else:
            print("  Account locked! Too many failed attempts.")


# Example 3: Finding digits of a number
print("\n--- Counting digits ---")
number = 123456
original = number
digit_count = 0

while number > 0:
    number = number // 10  # Remove the last digit
    digit_count += 1

print(f"The number {original} has {digit_count} digits")


# ---- while with else (just like for/else) ----
print("\n--- while/else ---")

# The else block runs when the while condition becomes False naturally
# (NOT when you use break)

count = 1
while count <= 3:
    print(f"  Count: {count}")
    count += 1
else:
    print("  Loop completed normally! (else block)")

print()

# Compare: else does NOT run if we break out
count = 1
while count <= 10:
    if count == 3:
        print(f"  Breaking at count {count}!")
        break
    print(f"  Count: {count}")
    count += 1
else:
    print("  This will NOT print because we used break")


# --- WHAT JUST HAPPENED? ---
# A while loop checks its condition BEFORE each iteration:
# 1. Check condition -> True? Run the body. False? Skip to after the loop.
# 2. After running the body, go back to step 1.
#
# The key difference from for loops:
# - for loop: "Do this for EACH item in a collection"
# - while loop: "Keep doing this UNTIL something changes"
#
# while True + break is a common pattern for menus and input validation
# where you want to loop indefinitely until a specific exit condition.


# --- KEY TAKEAWAYS ---
# 1. while loops repeat as long as the condition is True
# 2. ALWAYS make sure the condition will eventually become False!
# 3. Use for loops when you know the number of iterations
# 4. Use while loops when you're waiting for a condition to change
# 5. while True + break is great for menus and input validation
# 6. If stuck in an infinite loop, press Ctrl+C to stop the program
# 7. Common bug: forgetting to update the loop variable -> infinite loop!
# 8. while/else: else runs only if the loop completes without break


# --- TRY IT YOURSELF ---
# Challenge 1: Write a while loop that starts at 100 and keeps
#              halving (dividing by 2) until it's less than 1. Print each step.
#
# Challenge 2: Simulate a bank account. Start with $1000.
#              Keep withdrawing random amounts until balance reaches $0.
#
# Challenge 3: Write a number guessing game where the computer picks
#              a number and you have to guess it (use while True + break).
