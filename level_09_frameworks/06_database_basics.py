# ============================================
# Level 9 - Lesson 6: Database Basics with SQLite
# ============================================
# Real-life analogy: A database is like a super-powered
# spreadsheet. Imagine Google Sheets, but:
#   - It can hold millions of rows without slowing down
#   - Multiple people can use it at the same time
#   - It has a powerful search language (SQL)
#   - Your data survives even if the app crashes
#   - It enforces rules (e.g., "email must be unique")
#
# Up until now, we stored data in Python lists. The problem?
# Every time you restart your app, the data disappears.
# Databases solve that -- they save data to disk permanently.
#
# What you'll learn:
# - What a database is and why we need one
# - SQL vs NoSQL (briefly)
# - SQLite -- a database in a single file
# - Basic SQL commands: CREATE TABLE, INSERT, SELECT, UPDATE, DELETE
# - Python's built-in sqlite3 module
# - Parameterized queries (preventing SQL injection)
# ============================================

# NOTE: This file is a regular Python script (not a web server).
# Just run it:  python 06_database_basics.py
# It will create a file called "library.db" in the same folder.
# That file IS your database!

import sqlite3
import os


# --- THE CODE ---

# ---- Step 1: What is SQL? ----
#
# SQL (Structured Query Language) is the language databases speak.
# You write SQL commands to tell the database what to do:
#
#   CREATE TABLE  -> Make a new table (like a new spreadsheet tab)
#   INSERT INTO   -> Add a row
#   SELECT        -> Read/search for rows
#   UPDATE        -> Change existing rows
#   DELETE        -> Remove rows
#
# It reads almost like English:
#   SELECT title FROM books WHERE year > 2000
#   "Get the title from books where the year is greater than 2000"
#
# ---- SQL vs NoSQL (quick comparison) ----
#
#   SQL databases (relational):
#     - Data stored in tables with rows and columns
#     - Strict structure (schema)
#     - Examples: SQLite, PostgreSQL, MySQL
#     - Good for: structured data, relationships between data
#
#   NoSQL databases:
#     - Data stored as documents, key-value pairs, etc.
#     - Flexible structure
#     - Examples: MongoDB, Redis, Firebase
#     - Good for: unstructured data, rapid prototyping
#
# For now, we'll focus on SQL with SQLite.


# ---- Step 2: What is SQLite? ----
#
# SQLite is the simplest database in the world:
#   - No installation needed (it comes with Python!)
#   - Your entire database is ONE file (e.g., "library.db")
#   - Perfect for learning, small apps, and prototyping
#
# Analogy: If PostgreSQL is a huge bank vault, SQLite is a
# lockbox in your desk drawer. Simpler, but still secure.


# ---- Step 3: Connecting to a Database ----

# Clean up any previous run so we start fresh
db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "library.db")
if os.path.exists(db_path):
    os.remove(db_path)

# Connect to the database (creates the file if it doesn't exist)
connection = sqlite3.connect(db_path)

# A cursor is like a pen for the database -- you use it to
# write and read data.
cursor = connection.cursor()

print("Connected to library.db!")
print(f"Database file: {db_path}")
print()

# connection = the phone line to the database
# cursor = the person on the other end taking your orders


# ---- Step 4: CREATE TABLE ----
# First, we define the structure (schema) of our table.
# This is like setting up the column headers in a spreadsheet.

cursor.execute("""
    CREATE TABLE IF NOT EXISTS books (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        author TEXT NOT NULL,
        year INTEGER,
        rating REAL DEFAULT 0.0,
        genre TEXT DEFAULT 'Unknown'
    )
""")
connection.commit()

print("=== TABLE CREATED ===")
print("Created 'books' table with columns: id, title, author, year, rating, genre")
print()

# Breaking down the SQL:
#
#   CREATE TABLE IF NOT EXISTS books (
#       id INTEGER PRIMARY KEY AUTOINCREMENT,
#           -> "id" is a unique number, auto-assigned (1, 2, 3, ...)
#       title TEXT NOT NULL,
#           -> "title" is text, and it's required (can't be empty)
#       author TEXT NOT NULL,
#           -> "author" is text, also required
#       year INTEGER,
#           -> "year" is a whole number, optional
#       rating REAL DEFAULT 0.0,
#           -> "rating" is a decimal number, defaults to 0.0
#       genre TEXT DEFAULT 'Unknown'
#           -> "genre" is text, defaults to "Unknown"
#   )
#
# connection.commit() saves the changes to disk.
# Without commit(), your changes are lost!
#
# Analogy: commit() is like pressing Ctrl+S to save a document.


# ---- Step 5: INSERT (Create) ----
# Add rows to the table.

# Insert a single book
cursor.execute("""
    INSERT INTO books (title, author, year, rating, genre)
    VALUES (?, ?, ?, ?, ?)
""", ("The Hobbit", "J.R.R. Tolkien", 1937, 4.7, "Fantasy"))

# Insert multiple books at once
books_to_add = [
    ("1984", "George Orwell", 1949, 4.6, "Dystopian"),
    ("Dune", "Frank Herbert", 1965, 4.8, "Science Fiction"),
    ("Pride and Prejudice", "Jane Austen", 1813, 4.5, "Romance"),
    ("The Great Gatsby", "F. Scott Fitzgerald", 1925, 4.2, "Classic"),
    ("Neuromancer", "William Gibson", 1984, 4.3, "Cyberpunk"),
    ("Foundation", "Isaac Asimov", 1951, 4.6, "Science Fiction"),
]

cursor.executemany("""
    INSERT INTO books (title, author, year, rating, genre)
    VALUES (?, ?, ?, ?, ?)
""", books_to_add)

connection.commit()

print("=== BOOKS INSERTED ===")
print(f"Added 7 books to the database.")
print()

# IMPORTANT: See those ? marks? Those are PLACEHOLDERS.
# Never put variables directly in SQL strings!
#
# BAD (SQL injection vulnerability):
#   cursor.execute(f"INSERT INTO books (title) VALUES ('{title}')")
#
# GOOD (parameterized query):
#   cursor.execute("INSERT INTO books (title) VALUES (?)", (title,))
#
# Why? A malicious user could send:
#   title = "'; DROP TABLE books; --"
# With the BAD way, this would DELETE your entire table!
# With the GOOD way (? placeholders), it's just treated as text.
#
# executemany() inserts multiple rows in one call -- very efficient.


# ---- Step 6: SELECT (Read) ----
# The most common SQL operation -- reading data.

print("=== SELECT: All Books ===")
cursor.execute("SELECT * FROM books")
all_books = cursor.fetchall()

for book in all_books:
    print(f"  ID: {book[0]}, Title: {book[1]}, Author: {book[2]}, "
          f"Year: {book[3]}, Rating: {book[4]}, Genre: {book[5]}")
print()

# fetchall() returns a list of tuples. Each tuple is a row.
# book[0] = id, book[1] = title, book[2] = author, etc.


# Get books with named columns (much better!)
print("=== SELECT: With Column Names ===")
connection.row_factory = sqlite3.Row  # Enable column access by name
cursor = connection.cursor()          # Need a new cursor after changing row_factory

cursor.execute("SELECT * FROM books")
all_books = cursor.fetchall()

for book in all_books:
    print(f"  {book['title']} by {book['author']} ({book['year']}) - "
          f"Rating: {book['rating']}, Genre: {book['genre']}")
print()

# With sqlite3.Row, you can use book['title'] instead of book[0].
# Much more readable!


# Filtering with WHERE
print("=== SELECT: Science Fiction Books ===")
cursor.execute("SELECT title, author FROM books WHERE genre = ?", ("Science Fiction",))
scifi_books = cursor.fetchall()
for book in scifi_books:
    print(f"  {book['title']} by {book['author']}")
print()


# Ordering results
print("=== SELECT: Books Ordered by Rating (highest first) ===")
cursor.execute("SELECT title, rating FROM books ORDER BY rating DESC")
for book in cursor.fetchall():
    print(f"  {book['title']}: {book['rating']}")
print()


# Filtering with conditions
print("=== SELECT: Books After 1950 with Rating > 4.5 ===")
cursor.execute("""
    SELECT title, year, rating FROM books
    WHERE year > ? AND rating > ?
""", (1950, 4.5))
for book in cursor.fetchall():
    print(f"  {book['title']} ({book['year']}) - Rating: {book['rating']}")
print()


# Get just one result
print("=== SELECT: One Book (fetchone) ===")
cursor.execute("SELECT title, author FROM books WHERE id = ?", (1,))
one_book = cursor.fetchone()
if one_book:
    print(f"  {one_book['title']} by {one_book['author']}")
print()


# Count rows
print("=== SELECT: Count ===")
cursor.execute("SELECT COUNT(*) as total FROM books")
count = cursor.fetchone()
print(f"  Total books in database: {count['total']}")
print()


# ---- Step 7: UPDATE ----
# Change existing rows.

print("=== UPDATE: Change a Book's Rating ===")
cursor.execute("""
    UPDATE books SET rating = ? WHERE title = ?
""", (5.0, "Dune"))
connection.commit()

print(f"  Updated {cursor.rowcount} row(s).")

# Verify the change
cursor.execute("SELECT title, rating FROM books WHERE title = ?", ("Dune",))
updated = cursor.fetchone()
print(f"  {updated['title']} now has rating: {updated['rating']}")
print()

# cursor.rowcount tells you how many rows were affected.
# Always commit() after changing data!


# Update multiple fields at once
print("=== UPDATE: Multiple Fields ===")
cursor.execute("""
    UPDATE books SET rating = ?, genre = ? WHERE title = ?
""", (4.9, "Classic Fantasy", "The Hobbit"))
connection.commit()

cursor.execute("SELECT title, rating, genre FROM books WHERE title = ?", ("The Hobbit",))
updated = cursor.fetchone()
print(f"  {updated['title']}: rating={updated['rating']}, genre={updated['genre']}")
print()


# ---- Step 8: DELETE ----
# Remove rows from the table.

print("=== DELETE: Remove a Book ===")
cursor.execute("DELETE FROM books WHERE title = ?", ("The Great Gatsby",))
connection.commit()
print(f"  Deleted {cursor.rowcount} row(s).")

# Show remaining books
cursor.execute("SELECT title FROM books")
print("  Remaining books:")
for book in cursor.fetchall():
    print(f"    - {book['title']}")
print()


# ---- Step 9: Useful SQL Extras ----

# LIKE -- pattern matching (% is a wildcard)
print("=== BONUS: LIKE (pattern matching) ===")
cursor.execute("SELECT title FROM books WHERE title LIKE ?", ("%The%",))
for book in cursor.fetchall():
    print(f"  {book['title']}")
print()

# LIMIT -- restrict the number of results
print("=== BONUS: LIMIT (top 3 rated) ===")
cursor.execute("SELECT title, rating FROM books ORDER BY rating DESC LIMIT 3")
for book in cursor.fetchall():
    print(f"  {book['title']}: {book['rating']}")
print()


# ---- Step 10: Clean Up ----
# Always close the connection when you're done.

connection.close()
print("=== Database connection closed. ===")
print(f"Your data is saved in: {db_path}")
print("You can open this file with any SQLite browser tool!")


# --- WHAT JUST HAPPENED? ---
#
# We learned the fundamentals of databases using SQLite and Python:
#
# 1. CONNECT    -> sqlite3.connect("filename.db")
# 2. CREATE     -> cursor.execute("CREATE TABLE ...")
# 3. INSERT     -> cursor.execute("INSERT INTO ... VALUES (?)", (data,))
# 4. SELECT     -> cursor.execute("SELECT ... FROM ... WHERE ...")
# 5. UPDATE     -> cursor.execute("UPDATE ... SET ... WHERE ...")
# 6. DELETE     -> cursor.execute("DELETE FROM ... WHERE ...")
# 7. COMMIT     -> connection.commit()  (save changes!)
# 8. CLOSE      -> connection.close()
#
# Key patterns:
#   cursor.fetchall()  -> Get all matching rows
#   cursor.fetchone()  -> Get the first matching row
#   cursor.rowcount    -> How many rows were affected
#   connection.commit() -> Save changes to disk
#
# ALWAYS use ? placeholders instead of f-strings for SQL!
# This prevents SQL injection attacks.

# --- KEY TAKEAWAYS ---
# 1. A database stores data permanently (unlike Python lists).
# 2. SQLite is built into Python -- no installation needed.
# 3. SQL is the language for talking to databases (SELECT, INSERT, etc.).
# 4. Always use ? placeholders for variables -- NEVER use f-strings in SQL.
# 5. Always call connection.commit() after INSERT, UPDATE, or DELETE.
# 6. Use sqlite3.Row to access columns by name instead of index.
# 7. Always close the connection when done.

# --- TRY IT YOURSELF ---
# 1. Add a "pages" column to the books table and insert some page counts.
# 2. Write a query to find all books with more than 300 pages.
# 3. Create a second table called "authors" with: id, name, birth_year, country.
# 4. Insert some authors and write queries to find authors from a specific country.
# 5. Write a query that uses LIKE to find books with "the" in the title.
# 6. Try the GROUP BY clause: count how many books are in each genre.
