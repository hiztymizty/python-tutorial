# ============================================
# Level 7 - Lesson 1: File Reading and Writing
# ============================================
# Real-life analogy: Think of files like a notebook. You can open the
# notebook, read what is written inside, write new things on the pages,
# or add notes at the end. When you are done, you close the notebook
# and put it away. Python works with files the exact same way: open,
# read or write, then close.
#
# What you'll learn:
# - Opening files with open()
# - Reading files: .read(), .readline(), .readlines()
# - Writing files: mode 'w' (overwrite) and 'a' (append)
# - Working with text files
# - Closing files when you are done
# ============================================


# --- THE CODE ---

# First, let's CREATE a file to work with.
# We'll write some text into a file called "my_notes.txt"

# STEP 1: Writing to a file (creating it)
file = open("my_notes.txt", "w")  # "w" = write mode (creates or overwrites)
file.write("Line 1: Hello from Python!\n")
file.write("Line 2: Files are like notebooks.\n")
file.write("Line 3: You can read them and write to them.\n")
file.write("Line 4: This is the last line.\n")
file.close()  # Always close the file when done!

print("--- File created! Let's read it back. ---")
print()

# STEP 2: Reading the ENTIRE file at once with .read()
file = open("my_notes.txt", "r")  # "r" = read mode (default)
content = file.read()
file.close()

print("=== Using .read() (entire file as one string) ===")
print(content)

# STEP 3: Reading ONE line at a time with .readline()
file = open("my_notes.txt", "r")
first_line = file.readline()
second_line = file.readline()
file.close()

print("=== Using .readline() (one line at a time) ===")
print(f"First line:  {first_line}", end="")  # end="" because line already has \n
print(f"Second line: {second_line}", end="")
print()

# STEP 4: Reading ALL lines into a LIST with .readlines()
file = open("my_notes.txt", "r")
all_lines = file.readlines()
file.close()

print("=== Using .readlines() (list of lines) ===")
print(f"Type: {type(all_lines)}")
print(f"Number of lines: {len(all_lines)}")
for i, line in enumerate(all_lines, start=1):
    print(f"  Line {i}: {line}", end="")
print()
print()

# STEP 5: Looping through a file line by line (most memory-friendly)
file = open("my_notes.txt", "r")
print("=== Looping through the file directly ===")
for line in file:
    print(f"  > {line}", end="")
file.close()
print()
print()

# STEP 6: Appending to a file (adding to the end)
file = open("my_notes.txt", "a")  # "a" = append mode
file.write("Line 5: This was added later!\n")
file.write("Line 6: Append mode does not erase old content.\n")
file.close()

# Read it again to see the additions
file = open("my_notes.txt", "r")
print("=== After appending (file now has more lines) ===")
print(file.read())
file.close()

# STEP 7: Overwriting a file (be careful!)
file = open("my_notes.txt", "w")  # "w" mode erases everything first!
file.write("This is completely new content.\n")
file.write("The old content is gone forever.\n")
file.close()

file = open("my_notes.txt", "r")
print("=== After overwriting with 'w' mode ===")
print(file.read())
file.close()


# --- WHAT JUST HAPPENED? ---
#
# Let's break it down:
#
# open("my_notes.txt", "w")
#   - open() is a built-in Python function that opens a file.
#   - The first argument is the FILE NAME (or path).
#   - The second argument is the MODE:
#       "r" = read     (default -- just reading, no changes)
#       "w" = write    (creates new file or ERASES existing content)
#       "a" = append   (adds to the end, keeps existing content)
#   - It returns a "file object" that you store in a variable.
#
# file.write("some text\n")
#   - Writes text to the file.
#   - \n adds a new line at the end (like pressing Enter).
#   - Without \n, everything would be on one long line.
#
# file.close()
#   - Closes the file. This is IMPORTANT!
#   - Think of it like putting a book back on the shelf.
#   - If you forget to close, data might not be saved properly.
#   - (In the next lesson, we will learn a better way with "with".)
#
# file.read()
#   - Reads the ENTIRE file and returns it as one big string.
#   - Good for small files. Bad for huge files (uses lots of memory).
#
# file.readline()
#   - Reads the NEXT line and returns it as a string.
#   - Each call reads the next line (like a bookmark moving forward).
#   - Returns "" (empty string) when there are no more lines.
#
# file.readlines()
#   - Reads ALL lines and returns them as a LIST of strings.
#   - Each item in the list is one line, including the \n at the end.
#   - Example: ["Line 1\n", "Line 2\n", "Line 3\n"]
#
# for line in file:
#   - You can loop directly over a file object!
#   - This reads one line at a time, which is memory-efficient.
#   - Best approach for large files.
#
# THE THREE MODES COMPARED:
#
#   Mode   | File exists?       | File does not exist?
#   -------+--------------------+---------------------
#   "r"    | Opens for reading  | ERROR! (FileNotFoundError)
#   "w"    | ERASES and writes  | Creates new file
#   "a"    | Adds to the end    | Creates new file
#
# WARNING ABOUT "w" MODE:
#   "w" mode is like tearing out all pages from a notebook before
#   writing. Everything that was there before is GONE. Use it only
#   when you want to start fresh. Use "a" to add to existing content.
#
# FILE PATHS:
#   - "my_notes.txt" looks in the CURRENT directory.
#   - You can use full paths: "C:/Users/yourname/notes.txt"
#   - On Windows, use forward slashes / or double backslashes \\
#     because a single backslash \ has special meaning in strings.


# --- KEY TAKEAWAYS ---
# 1. open(filename, mode) opens a file. Always close() when done.
# 2. "r" = read, "w" = write (overwrites!), "a" = append.
# 3. .read() gets everything as one string.
# 4. .readline() gets one line at a time.
# 5. .readlines() gets all lines as a list.
# 6. Looping with "for line in file:" is the best way to read big files.
# 7. Always include \n when writing if you want separate lines.
# 8. "w" mode ERASES existing content. "a" mode preserves it.


# --- TRY IT YOURSELF ---
# Challenge 1: Create a file called "shopping.txt" and write a shopping
#              list of 5 items (one per line). Then read it back and
#              print each item with a number in front.
#
# Challenge 2: Open "shopping.txt" in append mode and add 2 more items.
#              Read and print the full list again.
#
# Challenge 3: Use .readlines() to count how many items are in your
#              shopping list. Print: "You have X items to buy."
