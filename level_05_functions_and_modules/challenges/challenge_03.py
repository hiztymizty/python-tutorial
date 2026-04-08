# ============================================
# Level 5 - Challenge 3: Default and Keyword Arguments
# ============================================
# Objective: Create functions with default values and use
# keyword arguments when calling them.
# ============================================


# --- TASK 1: Function with defaults ---
# Write a function "make_coffee" that takes:
#   size (default "medium")
#   milk (default True)
#   sugar (default 1)
# It should return a string like:
#   "medium coffee with milk and 1 sugar(s)"
#   "large coffee, no milk and 2 sugar(s)"

# Your code here:


# --- TASK 2: Call with keyword arguments ---
# Call make_coffee in these different ways:
# a) No arguments (all defaults)
# b) Just size="large"
# c) sugar=3, milk=False (keyword args in any order)
# d) "small", False, 0 (positional args)

# Your code here:


# --- TASK 3: Profile builder ---
# Write a function "build_profile" that takes:
#   name (required)
#   age (required)
#   city (default "Unknown")
#   hobby (default "Not specified")
#   employed (default True)
# Returns a formatted string with all the info.

# Your code here:


# --- TASK 4: Email formatter ---
# Write a function "format_email" that takes:
#   to (required)
#   subject (required)
#   body (default "")
#   urgent (default False)
#   cc (default None)
# Returns a formatted email string.
# If urgent is True, add "[URGENT]" before the subject.
# If cc is not None, add a CC line.

# Your code here:


# --- TASK 5: Power function ---
# Write a function "smart_power" that takes:
#   base (required)
#   exponent (default 2 -- so it squares by default)
#   show_work (default False)
# If show_work is True, print the calculation before returning.
# Returns base ** exponent.

# Your code here:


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

print("=== Challenge 3 Solutions ===\n")

# TASK 1:
def make_coffee(size="medium", milk=True, sugar=1):
    milk_str = "with milk" if milk else "no milk"
    return f"{size} coffee, {milk_str} and {sugar} sugar(s)"

# TASK 2:
print("--- Task 2: Calling make_coffee ---")
print(f"a) Defaults:    {make_coffee()}")
print(f"b) Large:       {make_coffee(size='large')}")
print(f"c) Keywords:    {make_coffee(sugar=3, milk=False)}")
print(f"d) Positional:  {make_coffee('small', False, 0)}")

# TASK 3:
print("\n--- Task 3: Profile builder ---")

def build_profile(name, age, city="Unknown", hobby="Not specified", employed=True):
    status = "Employed" if employed else "Unemployed"
    return (
        f"Name: {name}\n"
        f"  Age: {age}\n"
        f"  City: {city}\n"
        f"  Hobby: {hobby}\n"
        f"  Status: {status}"
    )

print(build_profile("Alice", 30, city="New York", hobby="Painting"))
print()
print(build_profile("Bob", 25, employed=False))
print()
print(build_profile("Charlie", 35))

# TASK 4:
print("\n--- Task 4: Email formatter ---")

def format_email(to, subject, body="", urgent=False, cc=None):
    if urgent:
        subject = f"[URGENT] {subject}"

    email = f"To: {to}\n"
    if cc:
        email += f"CC: {cc}\n"
    email += f"Subject: {subject}\n"
    email += f"---\n"
    email += body if body else "(No body)"

    return email

print(format_email("alice@mail.com", "Meeting Tomorrow", "See you at 3pm!"))
print()
print(format_email("boss@work.com", "Server Down!", urgent=True, cc="team@work.com"))
print()
print(format_email("friend@mail.com", "Hello", body="Just saying hi!"))

# TASK 5:
print("\n--- Task 5: Smart power ---")

def smart_power(base, exponent=2, show_work=False):
    result = base ** exponent
    if show_work:
        print(f"  Calculating: {base} ^ {exponent} = {result}")
    return result

print(f"smart_power(5) = {smart_power(5)}")
print(f"smart_power(2, 10) = {smart_power(2, 10)}")
print(f"smart_power(3, 3, show_work=True) = {smart_power(3, 3, show_work=True)}")
print(f"smart_power(7, show_work=True) = {smart_power(7, show_work=True)}")
