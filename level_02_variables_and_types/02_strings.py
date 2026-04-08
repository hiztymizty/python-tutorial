# ============================================
# Level 2 - Lesson 2: Strings
# ============================================
# Real-life analogy: Strings are like BEADED NECKLACES.
#
# Each bead is one character (a letter, number, space, or symbol).
# They're all strung together in a specific order. You can look
# at any single bead by its position, take a section of beads,
# or rearrange the whole necklace.
#
# What you'll learn:
# - Creating strings (single, double, and triple quotes)
# - Combining strings (concatenation with +)
# - Repeating strings (with *)
# - Accessing individual characters (indexing)
# - Getting a portion of a string (slicing)
# - Useful string methods
# - Escape characters (\n, \t, \\)
# - Finding the length of a string with len()
# ============================================


# --- THE CODE ---

# Creating strings -- three different ways
print("--- Creating strings ---")
greeting = "Hello, World!"          # Double quotes (most common)
name = 'Alice'                       # Single quotes (also fine)
long_text = """This is a
multi-line string.
It can span several lines!"""        # Triple quotes for multiple lines

print(greeting)
print(name)
print(long_text)

# String concatenation (gluing strings together with +)
print("\n--- String concatenation ---")
first_name = "John"
last_name = "Doe"
full_name = first_name + " " + last_name  # + joins strings together
print("Full name:", full_name)

# Be careful: you can only concatenate strings with strings!
# This would cause an error: "Age: " + 25
# You must convert the number to a string first:
age = 25
message = "Age: " + str(age)
print(message)

# String repetition (repeating with *)
print("\n--- String repetition ---")
laugh = "ha"
big_laugh = laugh * 3       # "hahaha"
print(big_laugh)

separator = "-" * 40
print(separator)

# String indexing (accessing individual characters)
# Think of it like house numbers on a street -- but starting at 0!
print("\n--- String indexing ---")
word = "Python"
#        P  y  t  h  o  n
#        0  1  2  3  4  5    (positive index, counting from the left)
#       -6 -5 -4 -3 -2 -1   (negative index, counting from the right)

print("First character:", word[0])     # P
print("Second character:", word[1])    # y
print("Last character:", word[-1])     # n
print("Second to last:", word[-2])     # o

# String slicing (getting a section of the string)
# Format: string[start:end]  -- start is included, end is NOT included
print("\n--- String slicing ---")
text = "Hello, World!"
#       H  e  l  l  o  ,     W  o  r  l  d  !
#       0  1  2  3  4  5  6  7  8  9  10 11 12

print("First 5 chars:", text[0:5])     # "Hello"
print("From index 7:", text[7:])       # "World!"
print("Up to index 5:", text[:5])      # "Hello"
print("Every 2nd char:", text[::2])    # "Hlo ol!"
print("Reversed:", text[::-1])         # "!dlroW ,olleH"

# A slice with [start:end:step]
print("Chars 0-10, every 3rd:", text[0:10:3])  # "HlWl"

# Common string methods
print("\n--- String methods ---")
sample = "  Hello, Python World!  "

print("Upper:", sample.upper())               # "  HELLO, PYTHON WORLD!  "
print("Lower:", sample.lower())               # "  hello, python world!  "
print("Stripped:", sample.strip())             # "Hello, Python World!"
print("Replace:", sample.replace("Python", "Awesome"))
print("Split:", sample.split())               # List of words

# More useful methods
sentence = "the quick brown fox jumps over the lazy dog"

print("\n--- More string methods ---")
print("Find 'fox':", sentence.find("fox"))           # 16 (the position where 'fox' starts)
print("Count 'the':", sentence.count("the"))         # 2
print("Starts with 'the':", sentence.startswith("the"))   # True
print("Ends with 'dog':", sentence.endswith("dog"))       # True

# The .join() method -- the opposite of .split()
words = ["Python", "is", "awesome"]
joined = " ".join(words)     # Joins list items with a space between them
print("Joined:", joined)     # "Python is awesome"

csv_line = ",".join(["Alice", "25", "New York"])
print("CSV:", csv_line)      # "Alice,25,New York"

# Escape characters (special characters that start with \)
print("\n--- Escape characters ---")
print("Line 1\nLine 2")           # \n = new line
print("Name:\tAlice")             # \t = tab (indentation)
print("She said \"hello\"")       # \" = literal quote inside double quotes
print('She said "hello"')         # Or just use single quotes outside
print("Backslash: \\")            # \\ = literal backslash

# String length with len()
print("\n--- String length ---")
my_string = "Python"
print("Length of 'Python':", len(my_string))   # 6

empty = ""
print("Length of empty string:", len(empty))   # 0

with_spaces = "Hello World"
print("Length of 'Hello World':", len(with_spaces))  # 11 (spaces count!)


# --- WHAT JUST HAPPENED? ---
#
# Strings are sequences of characters. Let's break down the key ideas:
#
# greeting = "Hello, World!"
#   - We created a string using double quotes and stored it in a variable.
#   - Single quotes ('...') and double quotes ("...") work exactly the same.
#   - Triple quotes ("""...""") let you write text across multiple lines.
#
# full_name = first_name + " " + last_name
#   - The + operator CONCATENATES (joins) strings end to end.
#   - We added a space " " in between so they don't smash together.
#   - "John" + " " + "Doe" becomes "John Doe"
#
# word[0]
#   - Indexing starts at 0, not 1! The first character is at position 0.
#   - This is like a row of mailboxes numbered starting from 0.
#   - Negative indices count from the end: -1 is the last character.
#
# text[0:5]
#   - Slicing gives you a PORTION of the string.
#   - The start index is INCLUDED, but the end index is NOT included.
#   - Think of it as: "start here, stop BEFORE here."
#   - [::2] means "from start to end, every 2nd character."
#   - [::-1] reverses the string (step of -1 goes backwards).
#
# sample.upper()
#   - Methods are actions you can perform on a string.
#   - They use dot notation: the_string.method_name()
#   - They don't change the original string! They return a NEW string.
#   - sample is still "  Hello, Python World!  " after calling .upper()
#
# len(my_string)
#   - len() is a built-in function (not a method) that counts characters.
#   - Spaces, punctuation, and special characters all count!


# --- KEY TAKEAWAYS ---
# 1. Strings are text, created with quotes: "hello", 'hello', or """hello""".
# 2. Concatenate (join) strings with +, repeat them with *.
# 3. Indexing: string[0] gets the first character. string[-1] gets the last.
# 4. Slicing: string[start:end] gets a portion. End is NOT included.
# 5. Useful methods: .upper(), .lower(), .strip(), .replace(), .split(),
#    .find(), .count(), .startswith(), .endswith(), .join()
# 6. Escape characters: \n (new line), \t (tab), \\ (backslash), \" (quote).
# 7. len(string) gives you the number of characters.
# 8. Strings are IMMUTABLE -- methods return new strings, not change the original.


# --- TRY IT YOURSELF ---
# Challenge 1: Create a string with your full name and print:
#              - Just your first name (using slicing)
#              - Your name in all caps
#              - The number of characters in your name
#
# Challenge 2: Take the string "Python Programming" and print:
#              - Every other character
#              - The string reversed
#              - How many times the letter 'P' appears (hint: be careful about case!)
#
# Challenge 3: Create a list of 3 of your favorite foods and use .join()
#              to print them separated by " and ".
