# ============================================
# Level 5 - Lesson 4: Return Values
# ============================================
# Real-life analogy: A vending machine. You put money in (arguments),
# press a button (call the function), and get a snack out (return
# value). The machine doesn't just SHOW you the snack -- it GIVES
# it to you so you can take it and do whatever you want with it.
#
# What you'll learn:
# - The `return` statement
# - What happens without return (returns None)
# - Returning multiple values (tuple unpacking)
# - Using returned values in variables
# - Return as an "exit" from the function
# ============================================


# --- THE CODE ---

# ---- The return statement ----
print("--- The return statement ---\n")

def add(a, b):
    return a + b

# The function GIVES us a value we can use:
result = add(3, 5)
print(f"3 + 5 = {result}")

# We can use the returned value directly:
print(f"10 + 20 = {add(10, 20)}")

# We can use it in calculations:
total = add(100, 200) + add(50, 50)
print(f"(100+200) + (50+50) = {total}")


# ---- What happens without return? ----
print("\n--- Without return: you get None ---\n")

def say_hi(name):
    print(f"Hi, {name}!")
    # No return statement!

result = say_hi("Alice")    # Prints "Hi, Alice!" but...
print(f"result = {result}")  # result is None!
print(f"type = {type(result)}")  # <class 'NoneType'>

# None is Python's way of saying "nothing" or "no value".
# If a function doesn't explicitly return something, it returns None.

# This is like asking a parrot to say "hello" -- the parrot SAYS it
# (print), but it doesn't HAND you anything (return). You hear it
# but you can't put it in your pocket.


# ---- Return vs Print: side by side ----
print("\n--- Return vs Print: side by side ---\n")

def multiply_print(a, b):
    """Prints the result (you can SEE it but can't USE it)."""
    print(a * b)

def multiply_return(a, b):
    """Returns the result (you can STORE it and USE it)."""
    return a * b

# With print:
print("Using multiply_print:")
x = multiply_print(4, 5)    # Shows 20 on screen
# print(f"Double it: {x * 2}")  # ERROR! Can't do math with None!

# With return:
print("\nUsing multiply_return:")
y = multiply_return(4, 5)   # Nothing shows on screen...
print(f"Result: {y}")        # ...but we have the value!
print(f"Double it: {y * 2}") # And we can use it!
print(f"Squared: {y ** 2}")  # And use it again!


# ---- Returning different types ----
print("\n--- Returning different types ---\n")

def get_name():
    return "Alice"         # Returns a string

def get_age():
    return 25              # Returns an integer

def get_scores():
    return [85, 92, 78]    # Returns a list

def is_adult(age):
    return age >= 18       # Returns a boolean

print(f"Name: {get_name()}")
print(f"Age: {get_age()}")
print(f"Scores: {get_scores()}")
print(f"Is 20 an adult? {is_adult(20)}")
print(f"Is 15 an adult? {is_adult(15)}")


# ---- Returning multiple values ----
print("\n--- Returning multiple values ---\n")

# Python lets you return multiple values at once!
# Under the hood, it packs them into a tuple.

def get_min_max(numbers):
    return min(numbers), max(numbers)

# Tuple unpacking -- grab each value into its own variable:
data = [5, 2, 8, 1, 9, 3]
lowest, highest = get_min_max(data)
print(f"Data: {data}")
print(f"Lowest: {lowest}, Highest: {highest}")


def calculate_rectangle(length, width):
    area = length * width
    perimeter = 2 * (length + width)
    return area, perimeter

a, p = calculate_rectangle(5, 3)
print(f"\nRectangle 5x3:")
print(f"  Area: {a}")
print(f"  Perimeter: {p}")

# You can also get all values as a tuple:
result_tuple = calculate_rectangle(10, 4)
print(f"\nAs a tuple: {result_tuple}")
print(f"Type: {type(result_tuple)}")


def get_user_info():
    return "Alice", 25, "alice@example.com"

name, age, email = get_user_info()
print(f"\nUser: {name}, Age: {age}, Email: {email}")


# ---- Return as an EXIT from the function ----
print("\n--- Return as an EXIT ---\n")

# When Python hits "return", it IMMEDIATELY leaves the function.
# Nothing after "return" will run.

def check_age(age):
    if age < 0:
        return "Invalid age!"   # Exits here if age is negative
    if age < 18:
        return "Minor"          # Exits here if under 18
    return "Adult"              # Only reached if 18 or older

print(f"Age -5: {check_age(-5)}")
print(f"Age 12: {check_age(12)}")
print(f"Age 25: {check_age(25)}")


# This is called "early return" -- a clean way to handle special cases:
def divide(a, b):
    if b == 0:
        return "Error: Cannot divide by zero!"  # Early exit!
    return a / b

print(f"\n10 / 3 = {divide(10, 3)}")
print(f"10 / 0 = {divide(10, 0)}")


# ---- Using returned values in real scenarios ----
print("\n--- Practical example: price calculator ---\n")

def calculate_discount(price, discount_percent):
    """Calculate the discounted price."""
    discount_amount = price * (discount_percent / 100)
    final_price = price - discount_amount
    return final_price

def calculate_tax(price, tax_rate=0.08):
    """Add tax to a price."""
    return price * (1 + tax_rate)

def format_price(amount):
    """Format a number as a dollar amount."""
    return f"${amount:.2f}"

# Chain them together:
original_price = 100.00
after_discount = calculate_discount(original_price, 20)  # 20% off
after_tax = calculate_tax(after_discount)

print(f"Original:     {format_price(original_price)}")
print(f"After 20% off: {format_price(after_discount)}")
print(f"After tax:     {format_price(after_tax)}")


# --- WHAT JUST HAPPENED? ---
#
# return value
#   ^     ^
#   |     +-- The value to send back (can be any type)
#   +-- The keyword that says "give this value back and EXIT"
#
# The vending machine analogy:
#   - You put in coins (arguments): vending_machine(coins=1.50)
#   - You press a button (call the function)
#   - The machine GIVES you a snack (return "Chips")
#   - You take the snack and eat it later (result = ... ; eat(result))
#
# Key behaviors of return:
#   1. Sends a value back to the caller
#   2. Immediately exits the function (nothing after it runs)
#   3. If no return statement, the function returns None
#   4. You can return multiple values separated by commas (they become a tuple)


# --- KEY TAKEAWAYS ---
# 1. "return" sends a value back and exits the function immediately.
# 2. Without return, a function returns None.
# 3. print() shows output; return gives a value you can store and reuse.
# 4. You can return multiple values: return a, b, c (creates a tuple).
# 5. Use tuple unpacking to grab multiple return values: x, y = func()
# 6. "Early return" is a clean pattern for handling special cases.


# --- TRY IT YOURSELF ---
# Challenge 1: Write a function "celsius_to_fahrenheit" that takes a
#              Celsius temperature and RETURNS the Fahrenheit value.
#              Formula: F = C * 9/5 + 32
#
# Challenge 2: Write a function "get_letter_grade" that takes a score
#              (0-100) and returns "A", "B", "C", "D", or "F".
#
# Challenge 3: Write a function "split_name" that takes a full name
#              like "Alice Smith" and returns the first and last name
#              as two separate values. Use tuple unpacking to grab them.
