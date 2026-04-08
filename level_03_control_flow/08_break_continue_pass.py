# ============================================
# Level 3 - Lesson 8: break, continue, pass
# ============================================
# Real-life analogies:
# - break:    Emergency exit in a building. Something happened, GET OUT NOW!
# - continue: Skipping a song in a playlist. "Nah, next one please."
# - pass:     An empty room. The room exists, but there's nothing in it yet.
#
# What you'll learn:
# - break -- exit a loop immediately
# - continue -- skip the rest of THIS iteration, go to the next one
# - pass -- do nothing (a placeholder)
# - When and why to use each one
# ============================================


# --- THE CODE ---

# ============================================================
# BREAK -- "Get me out of this loop RIGHT NOW!"
# ============================================================
print("=" * 50)
print("BREAK")
print("=" * 50)

# ---- Basic break ----
print("\n--- Basic break ---")

for i in range(10):  # Would normally count 0 to 9
    if i == 5:
        print(f"  Hit {i}! Breaking out of the loop!")
        break
    print(f"  Number: {i}")

print("Loop ended.\n")
# Output: 0, 1, 2, 3, 4, then breaks at 5
# Numbers 6, 7, 8, 9 are NEVER reached


# ---- break: Searching for an item ----
print("--- Searching for an item ---")

fruits = ["apple", "banana", "cherry", "mango", "kiwi", "grape"]
search_for = "mango"

for fruit in fruits:
    print(f"  Checking: {fruit}")
    if fruit == search_for:
        print(f"  FOUND '{search_for}'! Stopping search.")
        break
# Notice: "kiwi" and "grape" were never checked -- we stopped early!
# This is efficient: why keep looking after you found what you wanted?


# ---- break: First negative number ----
print("\n--- Finding first negative ---")

numbers = [4, 7, 2, -3, 8, -1, 5]

for num in numbers:
    if num < 0:
        print(f"  First negative number: {num}")
        break
    print(f"  {num} is positive, continuing...")


# ---- break with while loops ----
print("\n--- break with while ---")

# Password checker (simulated)
correct = "secret"
attempts_list = ["hello", "password", "secret"]
attempt_num = 0

while True:  # Infinite loop!
    guess = attempts_list[attempt_num]
    attempt_num += 1
    print(f"  Attempt {attempt_num}: '{guess}'")

    if guess == correct:
        print("  Correct password!")
        break  # This is the ONLY way out of a while True loop

print("Exited the loop.\n")


# ============================================================
# CONTINUE -- "Skip this one, go to the next!"
# ============================================================
print("=" * 50)
print("CONTINUE")
print("=" * 50)

# ---- Basic continue ----
print("\n--- Basic continue ---")

for i in range(8):
    if i == 3 or i == 6:
        print(f"  Skipping {i}!")
        continue  # Jump back to the top of the loop
    print(f"  Processing: {i}")

# Output: 0, 1, 2, skip 3, 4, 5, skip 6, 7
# Unlike break, the loop KEEPS GOING after continue


# ---- continue: Skip bad data ----
print("\n--- Skipping bad data ---")

data = [10, -5, 30, -2, 15, 0, 25, -8]
total = 0
valid_count = 0

print("Processing positive numbers only:")
for value in data:
    if value <= 0:
        print(f"  Skipping {value} (not positive)")
        continue  # Skip negative numbers and zero
    total += value
    valid_count += 1
    print(f"  Added {value} -> Running total: {total}")

print(f"Total of positive numbers: {total}")
print(f"Count of valid numbers: {valid_count}")


# ---- continue: Skip even numbers ----
print("\n--- Processing odd numbers only ---")

for i in range(1, 11):
    if i % 2 == 0:
        continue  # Skip even numbers
    print(f"  Odd number: {i}")


# ---- continue: Clean data processing ----
print("\n--- Clean data processing ---")

names = ["Alice", "", "Bob", "  ", "Charlie", "", "Diana"]

print("Valid names:")
for name in names:
    # Skip empty or whitespace-only strings
    if name.strip() == "":
        continue
    print(f"  - {name}")


# ============================================================
# PASS -- "Nothing to see here (yet)"
# ============================================================
print("\n" + "=" * 50)
print("PASS")
print("=" * 50)

# ---- Basic pass ----
print("\n--- Basic pass ---")

# pass is a placeholder. It does NOTHING.
# Why would you want that? Because Python requires SOMETHING in a code block.

# Without pass, this would cause a syntax error:
# if True:
#     (nothing here -> ERROR!)

# With pass, it's fine:
if True:
    pass  # We'll add code here later

print("The if statement above did nothing, and that's OK!")

# ---- pass: Placeholder during development ----
print("\n--- pass as a placeholder ---")

# When you're planning your code but haven't written it yet:

def calculate_tax():
    pass  # TODO: implement this later

def send_email():
    pass  # TODO: implement this later

# You can define the structure now and fill in the details later!
# Without pass, empty functions would cause a SyntaxError.

print("Functions defined with pass (no errors!)")


# ---- pass in loops ----
print("\n--- pass in loops ---")

# Sometimes you need a loop but don't want to do anything (yet):
for i in range(5):
    pass  # Placeholder - will add logic later

print("Loop ran 5 times but did nothing each time.")


# ---- pass vs continue ----
print("\n--- pass vs continue (they're different!) ---")

# PASS does nothing and continues to the NEXT LINE in the block:
print("Using pass:")
for i in range(3):
    if i == 1:
        pass  # Does nothing, but the print below STILL runs!
    print(f"  i = {i}")

# CONTINUE skips the rest of the iteration:
print("\nUsing continue:")
for i in range(3):
    if i == 1:
        continue  # Skip everything below, go to next iteration
    print(f"  i = {i}")


# ============================================================
# COMBINING break, continue, and conditions
# ============================================================
print("\n" + "=" * 50)
print("COMBINING THEM")
print("=" * 50)

# ---- Real-world example: Processing orders ----
print("\n--- Processing orders ---")

orders = [
    {"id": 1, "item": "Laptop", "price": 999.99, "status": "pending"},
    {"id": 2, "item": "Mouse", "price": 29.99, "status": "cancelled"},
    {"id": 3, "item": "Keyboard", "price": 79.99, "status": "pending"},
    {"id": 4, "item": "STOP", "price": 0, "status": "signal"},
    {"id": 5, "item": "Monitor", "price": 399.99, "status": "pending"},
]

total_revenue = 0

for order in orders:
    # Stop processing if we hit the STOP signal
    if order["item"] == "STOP":
        print(f"  STOP signal received. Halting.")
        break

    # Skip cancelled orders
    if order["status"] == "cancelled":
        print(f"  Order #{order['id']}: CANCELLED - skipping")
        continue

    # Process valid orders
    total_revenue += order["price"]
    print(f"  Order #{order['id']}: {order['item']} - ${order['price']:.2f} - PROCESSED")

print(f"Total revenue: ${total_revenue:.2f}")


# ---- Real-world example: Input validation ----
print("\n--- Input validation ---")

# Simulated user inputs
user_inputs = ["abc", "0", "-5", "42"]
input_index = 0

while True:
    user_input = user_inputs[input_index]
    input_index += 1
    print(f"  Input: '{user_input}'")

    # Check if it's a number
    if not user_input.lstrip('-').isdigit():
        print("    Not a number! Try again.")
        continue

    number = int(user_input)

    # Check if it's positive
    if number <= 0:
        print("    Must be positive! Try again.")
        continue

    # If we reach here, the input is valid!
    print(f"    Valid input: {number}")
    break

print(f"Accepted: {number}")


# --- WHAT JUST HAPPENED? ---
# break:    Immediately exits the ENTIRE loop. No more iterations.
# continue: Skips the REST of the CURRENT iteration. The loop continues
#           with the next item/iteration.
# pass:     Does absolutely nothing. It's a placeholder.
#
# Think of a loop as walking down a hallway with rooms:
# - break:    You find the emergency exit and leave the building
# - continue: You skip one room and move to the next one
# - pass:     You enter a room, look around, and there's nothing there


# --- KEY TAKEAWAYS ---
# 1. break EXITS the loop entirely (no more iterations)
# 2. continue SKIPS the current iteration and moves to the next
# 3. pass does NOTHING -- it's a placeholder for empty code blocks
# 4. break is great for searching (stop when you find what you need)
# 5. continue is great for filtering (skip items you don't want)
# 6. pass is great during development (plan structure before logic)
# 7. break and continue work in BOTH for and while loops
# 8. pass is NOT the same as continue! pass lets code below it run.


# --- TRY IT YOURSELF ---
# Challenge 1: Loop through numbers 1-50. Use break to stop when you
#              find the first number divisible by both 3 and 7.
#
# Challenge 2: Loop through a list of words. Use continue to skip any
#              word shorter than 4 characters. Print the remaining words.
#
# Challenge 3: Create a list of 5 function names (as strings). For each
#              one, define an empty function using pass. Then call them.
