# ============================================
# Level 7 - Lesson 4: Error Handling
# ============================================
# Real-life analogy: A SAFETY NET at a circus.
#
# Imagine trapeze artists flying through the air. They're skilled, but
# sometimes they slip. Without a safety net, a slip means disaster.
# With a safety net, they fall safely and the show goes on.
#
# In Python, errors WILL happen — a file might not exist, a user might
# type letters instead of numbers, a network might go down. Error
# handling is your safety net: it catches problems so your program
# doesn't crash.
#
# What you'll learn:
# - What exceptions (runtime errors) are
# - try / except — catching errors before they crash your program
# - Catching specific exceptions (ValueError, FileNotFoundError, etc.)
# - else block (runs only if NO error happened)
# - finally block (ALWAYS runs, no matter what)
# ============================================


# ============================================
# PART 1: What Are Exceptions?
# ============================================

# An exception is an error that happens WHILE your program is running.
# It's different from a syntax error (which Python catches before running).

# Here are some common exceptions you'll encounter:

# --- Example 1: TypeError ---
# print("Age: " + 25)   # Can't add string + integer  -->  TypeError

# --- Example 2: ValueError ---
# number = int("hello")  # Can't convert "hello" to int  -->  ValueError

# --- Example 3: ZeroDivisionError ---
# result = 10 / 0        # Can't divide by zero  -->  ZeroDivisionError

# --- Example 4: FileNotFoundError ---
# f = open("unicorn.txt")  # File doesn't exist  -->  FileNotFoundError

# --- Example 5: KeyError ---
# person = {"name": "Alice"}
# print(person["age"])   # Key doesn't exist  -->  KeyError

# --- Example 6: IndexError ---
# colors = ["red", "blue"]
# print(colors[5])       # Index out of range  -->  IndexError

# Without error handling, ANY of these would crash your entire program.
# Let's fix that!


# ============================================
# PART 2: try / except — Your Safety Net
# ============================================

# The basic pattern:
#   try:
#       risky code here
#   except:
#       what to do if something goes wrong

print("=" * 50)
print("PART 2: Basic try / except")
print("=" * 50)

# --- Without error handling (would crash!) ---
# number = int("hello")    # This would crash the program!

# --- With error handling ---
try:
    number = int("hello")                # This will fail...
except:
    print("Oops! That wasn't a number.") # ...but we catch it!

print("Program keeps running!")           # Life goes on!

# --- WHAT JUST HAPPENED? ---
# Line 1: try: tells Python "attempt the code below, but be ready for errors"
# Line 2: int("hello") fails — "hello" can't become a number
# Line 3: except: catches the error — instead of crashing, we handle it
# Line 4: The program continues normally after the try/except block


# ============================================
# PART 3: Catching SPECIFIC Exceptions
# ============================================

# Using a bare "except:" catches EVERYTHING — even errors you didn't
# expect. This is like wearing a blindfold: you catch the ball, but
# you also catch the cat, the vase, and a brick.
#
# It's much better to catch SPECIFIC exceptions.

print("\n" + "=" * 50)
print("PART 3: Catching specific exceptions")
print("=" * 50)

# --- Catching ValueError specifically ---
try:
    age = int(input("Enter your age (try typing 'abc'): "))
    print(f"You are {age} years old.")
except ValueError:
    print("That's not a valid number!")

# --- Catching multiple specific exceptions ---
print("\n--- Multiple except blocks ---")

def divide_numbers():
    try:
        x = int(input("Enter a number: "))
        y = int(input("Divide by: "))
        result = x / y
        print(f"{x} / {y} = {result}")
    except ValueError:
        print("Error: Please enter valid numbers!")
    except ZeroDivisionError:
        print("Error: You can't divide by zero!")

divide_numbers()

# --- WHAT JUST HAPPENED? ---
# We have TWO safety nets, each designed for a specific problem:
# - ValueError catches bad input (like typing "abc" instead of a number)
# - ZeroDivisionError catches division by zero
# Any OTHER error would still crash the program (which is often what you want,
# so you can find and fix unexpected bugs).


# ============================================
# PART 4: Getting the Error Message
# ============================================

print("\n" + "=" * 50)
print("PART 4: Getting the error message")
print("=" * 50)

# You can capture the error object using "as":

try:
    result = 10 / 0
except ZeroDivisionError as e:
    print(f"Error caught: {e}")           # "division by zero"
    print(f"Error type: {type(e).__name__}")  # "ZeroDivisionError"

# --- Catching multiple exceptions in one line ---
try:
    # numbers = [1, 2, 3]
    # print(numbers[10])   # IndexError
    value = int("oops")    # ValueError
except (ValueError, IndexError) as e:
    print(f"Something went wrong: {e}")


# ============================================
# PART 5: else Block — "If Nothing Went Wrong"
# ============================================

# The else block runs ONLY if the try block succeeded (no exceptions).

print("\n" + "=" * 50)
print("PART 5: The else block")
print("=" * 50)

# Think of it like:
# try:     "Attempt this..."
# except:  "If it failed, do this."
# else:    "If it worked, do this."

def safe_divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print(f"Cannot divide {a} by zero!")
    else:
        # This ONLY runs if no exception occurred
        print(f"{a} / {b} = {result}")
        return result

safe_divide(10, 3)     # Works fine  ->  else block runs
safe_divide(10, 0)     # Error       ->  except block runs

# --- Why use else instead of putting code in try? ---
# The else block keeps your try block SHORT. Only put the "risky" code
# in try. Put the "success" code in else. This way, you won't
# accidentally catch exceptions from code that wasn't supposed to fail.


# ============================================
# PART 6: finally Block — "Always Do This"
# ============================================

# The finally block ALWAYS runs — whether there was an error or not.
# It's like saying: "No matter what happens, always clean up."

print("\n" + "=" * 50)
print("PART 6: The finally block")
print("=" * 50)

# Analogy: Whether the circus act succeeds or the performer falls
# into the net, the lights always come back on at the end.

def read_file_safely(filename):
    file = None
    try:
        file = open(filename, "r")
        content = file.read()
        print(f"File has {len(content)} characters.")
    except FileNotFoundError:
        print(f"File '{filename}' not found!")
    else:
        print("File read successfully!")
    finally:
        # This ALWAYS runs — perfect for cleanup
        if file:
            file.close()
            print("File closed. (finally block ran)")
        else:
            print("No file to close. (finally block still ran!)")

read_file_safely("nonexistent_file.txt")  # File not found
print()
read_file_safely(__file__)                 # This file exists!


# ============================================
# PART 7: The Complete Pattern
# ============================================

print("\n" + "=" * 50)
print("PART 7: Complete try/except/else/finally")
print("=" * 50)

# Here's the full pattern all together:

def process_number(text):
    """Convert text to a number, double it, and report."""
    try:
        # RISKY code — might fail
        number = int(text)
    except ValueError:
        # Runs ONLY if try failed
        print(f"  '{text}' is not a valid number!")
    else:
        # Runs ONLY if try succeeded
        doubled = number * 2
        print(f"  {number} doubled is {doubled}")
    finally:
        # ALWAYS runs
        print(f"  Done processing '{text}'.")

print("Processing '42':")
process_number("42")

print("\nProcessing 'abc':")
process_number("abc")


# ============================================
# PART 8: Common Exceptions Reference
# ============================================

print("\n" + "=" * 50)
print("PART 8: Common exceptions you'll encounter")
print("=" * 50)

# Here's a quick reference of exceptions you'll see most often:

exceptions_guide = {
    "ValueError":          "Wrong value type (e.g., int('hello'))",
    "TypeError":           "Wrong data type in operation (e.g., '5' + 3)",
    "KeyError":            "Dictionary key doesn't exist",
    "IndexError":          "List index out of range",
    "FileNotFoundError":   "File doesn't exist",
    "ZeroDivisionError":   "Division by zero",
    "AttributeError":      "Object doesn't have that attribute/method",
    "ImportError":         "Module can't be imported",
    "NameError":           "Variable name not defined",
    "PermissionError":     "No permission to access file/resource",
}

for exception, description in exceptions_guide.items():
    print(f"  {exception:25s} -> {description}")


# ============================================
# PART 9: Practical Example — Safe User Input
# ============================================

print("\n" + "=" * 50)
print("PART 9: Practical — safe user input")
print("=" * 50)

def get_integer(prompt, min_val=None, max_val=None):
    """Keep asking until the user gives a valid integer."""
    while True:
        try:
            value = int(input(prompt))
        except ValueError:
            print("  Please enter a whole number!")
            continue

        # Check range (if specified)
        if min_val is not None and value < min_val:
            print(f"  Must be at least {min_val}!")
            continue
        if max_val is not None and value > max_val:
            print(f"  Must be at most {max_val}!")
            continue

        return value  # Valid!

age = get_integer("Enter your age (1-150): ", min_val=1, max_val=150)
print(f"Your age: {age}")


# ============================================
# PART 10: Practical Example — Safe Dictionary Access
# ============================================

print("\n" + "=" * 50)
print("PART 10: Safe dictionary access")
print("=" * 50)

student_grades = {
    "Alice": 92,
    "Bob": 85,
    "Charlie": 78,
}

def get_grade(name):
    try:
        grade = student_grades[name]
    except KeyError:
        print(f"  Student '{name}' not found in records.")
        return None
    else:
        print(f"  {name}'s grade: {grade}")
        return grade

get_grade("Alice")      # Found
get_grade("Zara")       # Not found

# Note: For dictionaries, you can also use .get() instead of try/except:
# grade = student_grades.get("Zara", "Not found")
# But try/except is essential when .get() isn't available (like file operations).


# ============================================
# --- KEY TAKEAWAYS ---
# ============================================
# 1. EXCEPTIONS are errors that happen during program execution
# 2. try/except is your SAFETY NET — it catches errors gracefully
# 3. Catch SPECIFIC exceptions (ValueError, KeyError, etc.) — not everything
# 4. Use "as e" to get the actual error message
# 5. else runs ONLY when try succeeds (no errors)
# 6. finally ALWAYS runs — perfect for cleanup (closing files, etc.)
# 7. The full pattern: try -> except -> else -> finally
# 8. A bare "except:" is bad practice — always specify the exception type
#
# The circus analogy:
# - try       = the trapeze act (the risky part)
# - except    = the safety net (catches you if you fall)
# - else      = the victory bow (only if you didn't fall)
# - finally   = the lights coming on (happens no matter what)
# ============================================


# ============================================
# --- TRY IT YOURSELF ---
# ============================================
# Exercise 1: Write a function that takes two strings, converts them
#             to floats, and divides the first by the second. Handle
#             ValueError (bad input) and ZeroDivisionError separately.
#
# Exercise 2: Write a program that asks the user for a filename and
#             tries to read it. If the file doesn't exist, print a
#             friendly message. If it does exist, print the first 3 lines.
#
# Exercise 3: Create a function that safely accesses nested dictionary
#             keys. Example: safe_get(data, "users", "alice", "age")
#             Should return None if any key doesn't exist.
# ============================================
