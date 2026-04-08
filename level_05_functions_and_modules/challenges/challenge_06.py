# ============================================
# Level 5 - Challenge 6: Fix Scope-Related Bugs
# ============================================
# Objective: Find and fix the scope-related bugs in the code below.
# Each function has a bug related to variable scope.
# ============================================


# --- BUG 1: The disappearing variable ---
# This function should print a welcome message, but it crashes.
# Fix it WITHOUT using the "global" keyword.

def create_welcome():
    message = "Welcome to Python!"

# create_welcome()
# print(message)  # Bug! "message" is local to the function.

# Your fix here:


# --- BUG 2: The unchanging counter ---
# This code tries to count how many times greet() is called,
# but the counter never changes. Fix it WITHOUT "global".

call_count = 0

def greet_buggy(name):
    call_count = call_count + 1  # Bug! This crashes.
    return f"Hello, {name}! (Call #{call_count})"

# print(greet_buggy("Alice"))
# print(greet_buggy("Bob"))
# print(f"Total calls: {call_count}")

# Your fix here:


# --- BUG 3: The overwritten list ---
# This function should ADD items to a shopping list, but it
# keeps resetting the list.

def add_to_cart_buggy(item):
    cart = []  # Bug! This resets the cart every time!
    cart.append(item)
    return cart

# print(add_to_cart_buggy("apple"))   # ['apple'] -- looks right
# print(add_to_cart_buggy("banana"))  # ['banana'] -- oops, apple is gone!

# Your fix here:


# --- BUG 4: The confused total ---
# This function should calculate a running total, but it doesn't
# work correctly.

total = 0

def add_to_total_buggy(amount):
    total = total + amount  # Bug! UnboundLocalError
    return total

# print(add_to_total_buggy(10))
# print(add_to_total_buggy(20))

# Your fix here (use return values, not global!):


# --- BUG 5: The shadowed built-in ---
# This code accidentally breaks a built-in function.

# list = [1, 2, 3]  # Bug! "list" is a built-in function name!
# print(list)
# new_list = list("hello")  # This will crash because "list" is now [1,2,3]

# Your fix here:


# ============================================
# SOLUTIONS
# ============================================
#
#
#
#
#
#
#
#
#
#
#
#
#
#

# --- SOLUTIONS ---

print("=== Challenge 6 Solutions ===\n")

# BUG 1 FIX: Return the message from the function
print("--- Bug 1 Fix: Return the value ---")

def create_welcome_fixed():
    message = "Welcome to Python!"
    return message  # Return it instead of leaving it trapped inside!

result = create_welcome_fixed()
print(result)

# BUG 2 FIX: Pass count as parameter and return it
print("\n--- Bug 2 Fix: Use parameters and return values ---")

def greet_fixed(name, count):
    count = count + 1
    return f"Hello, {name}! (Call #{count})", count

call_count = 0
greeting, call_count = greet_fixed("Alice", call_count)
print(greeting)
greeting, call_count = greet_fixed("Bob", call_count)
print(greeting)
greeting, call_count = greet_fixed("Charlie", call_count)
print(greeting)
print(f"Total calls: {call_count}")

# BUG 3 FIX: Pass the cart as a parameter
print("\n--- Bug 3 Fix: Pass the list in ---")

def add_to_cart_fixed(cart, item):
    cart.append(item)
    return cart

my_cart = []
add_to_cart_fixed(my_cart, "apple")
print(f"After apple: {my_cart}")
add_to_cart_fixed(my_cart, "banana")
print(f"After banana: {my_cart}")
add_to_cart_fixed(my_cart, "milk")
print(f"After milk: {my_cart}")

# BUG 4 FIX: Use return values to track the running total
print("\n--- Bug 4 Fix: Return the new total ---")

def add_to_total_fixed(current_total, amount):
    return current_total + amount

running_total = 0
running_total = add_to_total_fixed(running_total, 10)
print(f"After adding 10: {running_total}")
running_total = add_to_total_fixed(running_total, 20)
print(f"After adding 20: {running_total}")
running_total = add_to_total_fixed(running_total, 30)
print(f"After adding 30: {running_total}")

# BUG 5 FIX: Don't use built-in names as variable names
print("\n--- Bug 5 Fix: Don't shadow built-in names ---")

my_numbers = [1, 2, 3]  # Use a descriptive name, not "list"!
print(f"my_numbers: {my_numbers}")
new_list = list("hello")  # Now list() works correctly!
print(f"list('hello'): {new_list}")
print()
print("Never use these as variable names: list, dict, str, int, ")
print("float, type, print, input, len, max, min, sum, range, etc.")
