# ============================================
# Level 2 - Lesson 5: Type Conversion
# ============================================
# Real-life analogy: Type conversion is like TRANSLATING
# between languages.
#
# Imagine you have the number 42 written on a card. That's
# a number -- you can do math with it. Now imagine writing
# "42" on a card with quotation marks. That's TEXT -- it
# looks like a number, but your calculator won't accept it.
#
# Type conversion is like having a translator who can turn
# "42" (text) into 42 (number) and back again.
#
# What you'll learn:
# - Converting with int(), str(), float(), bool()
# - Why type conversion matters
# - Common conversion scenarios
# - What happens when conversion fails
# - Checking types with type()
# ============================================


# --- THE CODE ---

# Checking types with type()
print("--- Checking types ---")
print("type(42):", type(42))           # <class 'int'>
print("type(3.14):", type(3.14))       # <class 'float'>
print("type('hello'):", type("hello")) # <class 'str'>
print("type(True):", type(True))       # <class 'bool'>

# Converting to integers with int()
print("\n--- Converting to integers with int() ---")
print("int(3.7):", int(3.7))           # 3 (chops off decimal, does NOT round)
print("int(3.2):", int(3.2))           # 3
print("int(-3.7):", int(-3.7))         # -3 (truncates toward zero)
print("int('42'):", int("42"))         # 42 (string to integer)
print("int(True):", int(True))         # 1
print("int(False):", int(False))       # 0

# Converting to floats with float()
print("\n--- Converting to floats with float() ---")
print("float(42):", float(42))         # 42.0
print("float('3.14'):", float("3.14")) # 3.14
print("float('7'):", float("7"))       # 7.0
print("float(True):", float(True))     # 1.0

# Converting to strings with str()
print("\n--- Converting to strings with str() ---")
print("str(42):", str(42))             # "42"
print("str(3.14):", str(3.14))         # "3.14"
print("str(True):", str(True))         # "True"
print("str(None):", str(None))         # "None"

# Converting to booleans with bool()
print("\n--- Converting to booleans with bool() ---")
print("bool(1):", bool(1))             # True
print("bool(0):", bool(0))             # False
print("bool('hello'):", bool("hello")) # True
print("bool(''):", bool(""))           # False

# Why type conversion matters -- a real example
print("\n--- Why conversion matters ---")
# Imagine you ask the user for their age (input() always gives a string):
age_string = "25"  # This is what input() would give you

# This WON'T work (you can't add a string and a number):
# next_year = age_string + 1  # TypeError!

# You MUST convert first:
age_number = int(age_string)
next_year = age_number + 1
print("Age:", age_number)
print("Next year you'll be:", next_year)

# Another common scenario: building a message with numbers
price = 9.99
quantity = 3
total = price * quantity

# This won't work: "Total: " + total   (can't add string + float)
# Option 1: Convert to string
message = "Total: $" + str(round(total, 2))
print(message)

# Option 2: Use f-strings (much easier -- covered in Lesson 7!)
print(f"Total: ${total:.2f}")

# Common conversion scenarios
print("\n--- Common conversion scenarios ---")

# Scenario 1: User input (always a string) to number
user_age = "30"          # Pretend this came from input()
actual_age = int(user_age)
print("In 10 years:", actual_age + 10)

# Scenario 2: Joining numbers into a sentence
x = 10
y = 20
# "10 + 20 = 30" -- need to convert everything to strings for concatenation
result = str(x) + " + " + str(y) + " = " + str(x + y)
print(result)

# Scenario 3: Float to integer (for whole number results)
exact_result = 10 / 3          # 3.3333...
whole_result = int(exact_result)
print("Exact:", exact_result, "-> Whole:", whole_result)

# Scenario 4: Checking if a string is a "number"
text = "123"
print(f"Is '{text}' all digits?", text.isdigit())  # True

text2 = "12.3"
print(f"Is '{text2}' all digits?", text2.isdigit())  # False (. is not a digit)

text3 = "hello"
print(f"Is '{text3}' all digits?", text3.isdigit())  # False

# What happens when conversion FAILS
print("\n--- When conversion fails ---")
# If you try to convert something that doesn't make sense,
# Python will raise a ValueError. For example:
#
# int("hello")     # ValueError: invalid literal for int()
# int("3.14")      # ValueError: can't convert decimal string directly to int
# float("abc")     # ValueError: could not convert string to float
#
# The safe way to handle this (you'll learn more about this later):
text = "not_a_number"
print(f"Trying to convert '{text}' to int...")
try:
    number = int(text)
    print("Success:", number)
except ValueError:
    print("Oops! That's not a valid number.")

# NOTE: int("3.14") fails! You need to do int(float("3.14")) instead.
print("\nConverting '3.14' to int the safe way:")
print("int(float('3.14')):", int(float("3.14")))  # Convert to float first, then int

# Type checking in practice
print("\n--- Type checking ---")
value = 42
print("Is it an int?", type(value) == int)       # True
print("Is it a str?", type(value) == str)         # False

# A more Pythonic way (you'll learn about isinstance later):
print("isinstance(42, int):", isinstance(42, int))          # True
print("isinstance('hi', str):", isinstance("hi", str))      # True
print("isinstance(3.14, float):", isinstance(3.14, float))  # True


# --- WHAT JUST HAPPENED? ---
#
# type(42) -> <class 'int'>
#   - type() tells you what kind of data a value is.
#   - It's like asking "what language is this written in?"
#
# int(3.7) -> 3
#   - int() converts to integer by TRUNCATING (chopping off the decimal).
#   - It does NOT round! 3.7 becomes 3, not 4.
#   - It's like cutting off everything after the decimal point.
#
# int("42") -> 42
#   - Converts the string "42" to the number 42.
#   - The string MUST contain a valid integer, or you'll get an error.
#   - int("hello") would crash your program.
#
# str(42) -> "42"
#   - Converts the number 42 to the string "42".
#   - Now you can concatenate it with other strings.
#   - You need this when building messages with +.
#
# try/except ValueError
#   - This is a sneak peek at ERROR HANDLING (you'll learn more later).
#   - "try" means "attempt this code."
#   - "except" means "if it fails with this error, do this instead."
#   - It prevents your program from crashing on bad input.
#
# int(float("3.14")) -> 3
#   - int() can't handle "3.14" directly (it's not a valid integer string).
#   - But float("3.14") gives 3.14, and then int(3.14) gives 3.
#   - Sometimes you need to convert in TWO steps!


# --- KEY TAKEAWAYS ---
# 1. type() tells you what type a value is.
# 2. int() converts to integer (truncates decimals, doesn't round).
# 3. float() converts to decimal number.
# 4. str() converts to text string.
# 5. bool() converts to True/False.
# 6. input() always returns a string -- you must convert it to do math!
# 7. Invalid conversions (like int("hello")) cause a ValueError.
# 8. int("3.14") fails -- convert to float first, then to int.
# 9. Use .isdigit() to check if a string looks like a whole number.


# --- TRY IT YOURSELF ---
# Challenge 1: Convert the string "100" to an integer, add 50, then convert
#              the result back to a string and print it.
#
# Challenge 2: What does int(-3.9) return? What about int(3.9)?
#              Try to predict before running!
#
# Challenge 3: Try converting these with int() and see what happens:
#              "42", "42.5", "hello", "True", True
#              Which ones work? Which ones fail?
