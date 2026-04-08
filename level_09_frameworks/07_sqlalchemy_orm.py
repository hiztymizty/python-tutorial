# ============================================
# Level 9 - Lesson 7: SQLAlchemy ORM
# ============================================
# Real-life analogy: Imagine you're visiting a country where
# they speak a different language. You COULD learn their
# language (SQL), or you could hire a translator who converts
# your words into theirs and back.
#
# SQLAlchemy is that translator. Instead of writing raw SQL:
#   cursor.execute("SELECT * FROM books WHERE year > 2000")
#
# You write Python:
#   session.query(Book).filter(Book.year > 2000).all()
#
# ORM stands for "Object-Relational Mapping":
#   Object    = Python class/object
#   Relational = Database table
#   Mapping    = The connection between them
#
# Each table becomes a Python class.
# Each row becomes a Python object.
# Each column becomes a class attribute.
#
# What you'll learn:
# - What an ORM is and why it's useful
# - Installing SQLAlchemy
# - Defining models (tables as Python classes)
# - Creating the database and tables
# - CRUD operations through SQLAlchemy
# - Sessions and transactions
# ============================================

# NOTE: To run this file:
#   1. Install:  pip install sqlalchemy
#   2. Run:      python 07_sqlalchemy_orm.py
#   It will create "bookstore.db" in the same folder.

import os
from datetime import datetime

from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime, Text
from sqlalchemy.orm import declarative_base, sessionmaker


# --- THE CODE ---

# ---- Step 1: Set Up the Engine ----
# The engine is the connection to your database.
# Think of it as the phone line between Python and the database.

db_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "bookstore.db")

# Clean up previous run
if os.path.exists(db_path):
    os.remove(db_path)

engine = create_engine(f"sqlite:///{db_path}", echo=False)

# "sqlite:///bookstore.db" means: use SQLite, file is bookstore.db
# echo=False means: don't print every SQL query (set to True for debugging)
#
# For other databases, you'd change the connection string:
#   PostgreSQL: "postgresql://user:password@localhost/mydb"
#   MySQL:      "mysql://user:password@localhost/mydb"
# The rest of your code stays the same! That's the power of an ORM.


# ---- Step 2: Create the Base Class ----
# Every model (table) will inherit from this base class.

Base = declarative_base()

# Think of Base as the template that all your tables share.
# It gives them the ability to map to database tables.


# ---- Step 3: Define a Model (Table) ----
# This is where the magic happens. Instead of writing
# CREATE TABLE SQL, you write a Python class!

class Book(Base):
    __tablename__ = "books"  # The actual table name in the database

    id = Column(Integer, primary_key=True, autoincrement=True)
    title = Column(String(200), nullable=False)
    author = Column(String(100), nullable=False)
    year = Column(Integer)
    rating = Column(Float, default=0.0)
    genre = Column(String(50), default="Unknown")
    description = Column(Text, nullable=True)
    created_at = Column(DateTime, default=datetime.now)

    def __repr__(self):
        return f"<Book(id={self.id}, title='{self.title}', author='{self.author}')>"

# Let's compare -- same table, two ways:
#
# RAW SQL:
#   CREATE TABLE books (
#       id INTEGER PRIMARY KEY AUTOINCREMENT,
#       title VARCHAR(200) NOT NULL,
#       author VARCHAR(100) NOT NULL,
#       year INTEGER,
#       rating FLOAT DEFAULT 0.0,
#       genre VARCHAR(50) DEFAULT 'Unknown',
#       description TEXT,
#       created_at DATETIME
#   );
#
# SQLALCHEMY:
#   class Book(Base):
#       __tablename__ = "books"
#       id = Column(Integer, primary_key=True, autoincrement=True)
#       title = Column(String(200), nullable=False)
#       ...
#
# Same result, but the SQLAlchemy version is:
#   - Pure Python (no SQL to learn)
#   - IDE-friendly (autocomplete works!)
#   - Database-agnostic (works with SQLite, PostgreSQL, MySQL, etc.)
#
# __repr__ is a special method that controls how the object looks
# when you print it. Without it, you'd see <Book object at 0x...>


# ---- Step 4: Create the Tables ----
# This takes all your model classes and creates the actual tables.

Base.metadata.create_all(engine)
print("=== Database and tables created! ===")
print(f"Database file: {db_path}")
print()


# ---- Step 5: Create a Session ----
# A session is your workspace for database operations.
# Think of it like a shopping cart:
#   - You add items to the cart (session)
#   - You review your cart
#   - You checkout (commit) to finalize the purchase
#   - If something goes wrong, you can empty the cart (rollback)

Session = sessionmaker(bind=engine)
session = Session()

# sessionmaker creates a Session class tied to your engine.
# Session() creates an actual session instance.
# You'll use this session for ALL database operations.


# ---- Step 6: CREATE -- Adding Data ----

print("=== CREATE: Adding Books ===")

# Add a single book
book1 = Book(
    title="The Hobbit",
    author="J.R.R. Tolkien",
    year=1937,
    rating=4.7,
    genre="Fantasy",
    description="A hobbit goes on an unexpected adventure.",
)
session.add(book1)

# Add multiple books at once
more_books = [
    Book(title="1984", author="George Orwell", year=1949,
         rating=4.6, genre="Dystopian"),
    Book(title="Dune", author="Frank Herbert", year=1965,
         rating=4.8, genre="Science Fiction"),
    Book(title="Pride and Prejudice", author="Jane Austen", year=1813,
         rating=4.5, genre="Romance"),
    Book(title="Neuromancer", author="William Gibson", year=1984,
         rating=4.3, genre="Cyberpunk"),
    Book(title="Foundation", author="Isaac Asimov", year=1951,
         rating=4.6, genre="Science Fiction"),
]
session.add_all(more_books)

# IMPORTANT: Nothing is saved yet! It's all in the "shopping cart."
# You must commit to save:
session.commit()

print("  Added 6 books to the database.")
print(f"  book1 now has id: {book1.id}")  # ID is assigned after commit!
print()

# Notice: we didn't write any SQL. We just created Python objects
# and told the session to save them.
#
# session.add(one_thing)      -> Add one item
# session.add_all([list])     -> Add many items
# session.commit()            -> Save everything to the database


# ---- Step 7: READ -- Querying Data ----

print("=== READ: All Books ===")
all_books = session.query(Book).all()
for book in all_books:
    print(f"  {book.id}. {book.title} by {book.author} "
          f"({book.year}) - Rating: {book.rating}")
print()

# session.query(Book).all()  is equivalent to:
#   SELECT * FROM books


# Filter (WHERE clause)
print("=== READ: Science Fiction Books ===")
scifi = session.query(Book).filter(Book.genre == "Science Fiction").all()
for book in scifi:
    print(f"  {book.title} by {book.author}")
print()

# .filter(Book.genre == "Science Fiction")  is equivalent to:
#   WHERE genre = 'Science Fiction'


# Multiple filters
print("=== READ: Books After 1950 with Rating > 4.5 ===")
filtered = (
    session.query(Book)
    .filter(Book.year > 1950)
    .filter(Book.rating > 4.5)
    .all()
)
for book in filtered:
    print(f"  {book.title} ({book.year}) - Rating: {book.rating}")
print()


# Ordering
print("=== READ: Books Ordered by Rating (highest first) ===")
ordered = session.query(Book).order_by(Book.rating.desc()).all()
for book in ordered:
    print(f"  {book.title}: {book.rating}")
print()

# .order_by(Book.rating.desc())  is equivalent to:
#   ORDER BY rating DESC


# Get one result
print("=== READ: Get Book by ID ===")
book = session.query(Book).filter(Book.id == 1).first()
if book:
    print(f"  Found: {book.title} by {book.author}")
print()

# .first() returns the first match, or None if nothing found.
# You can also use .get() for primary key lookups:
#   book = session.get(Book, 1)  # Get book with id=1


# Get by primary key
print("=== READ: Get by Primary Key ===")
book = session.get(Book, 3)
if book:
    print(f"  Book #3: {book.title}")
print()


# Count
print("=== READ: Count ===")
total = session.query(Book).count()
print(f"  Total books: {total}")
print()


# LIKE (pattern matching)
print("=== READ: LIKE Pattern Matching ===")
matches = session.query(Book).filter(Book.title.like("%The%")).all()
for book in matches:
    print(f"  {book.title}")
print()

# .like("%The%")  is equivalent to:  WHERE title LIKE '%The%'


# ---- Step 8: UPDATE -- Modifying Data ----

print("=== UPDATE: Change a Book's Rating ===")

# Method 1: Get the object, change it, commit
dune = session.query(Book).filter(Book.title == "Dune").first()
old_rating = dune.rating
dune.rating = 5.0
session.commit()

print(f"  Dune: {old_rating} -> {dune.rating}")
print()

# That's it! Just change the Python attribute and commit.
# SQLAlchemy tracks the change and writes the SQL for you.
#
# Equivalent SQL:  UPDATE books SET rating = 5.0 WHERE title = 'Dune'

# Method 2: Bulk update (change many rows at once)
print("=== UPDATE: Bulk Update ===")
updated_count = (
    session.query(Book)
    .filter(Book.genre == "Science Fiction")
    .update({"rating": 4.9})
)
session.commit()
print(f"  Updated {updated_count} science fiction books to rating 4.9")
print()


# ---- Step 9: DELETE -- Removing Data ----

print("=== DELETE: Remove a Book ===")

# Method 1: Get the object, delete it
neuromancer = session.query(Book).filter(Book.title == "Neuromancer").first()
if neuromancer:
    session.delete(neuromancer)
    session.commit()
    print(f"  Deleted: {neuromancer.title}")
print()

# Method 2: Bulk delete
# deleted_count = session.query(Book).filter(Book.rating < 4.0).delete()
# session.commit()


# ---- Step 10: Verify Final State ----

print("=== FINAL STATE OF DATABASE ===")
all_books = session.query(Book).order_by(Book.id).all()
for book in all_books:
    print(f"  {book.id}. {book.title} by {book.author} "
          f"({book.year}) - Rating: {book.rating}, Genre: {book.genre}")
print()


# ---- Step 11: Sessions and Transactions ----
#
# A transaction is a group of operations that either ALL succeed
# or ALL fail. Think of transferring money:
#   1. Subtract $100 from Account A
#   2. Add $100 to Account B
#
# If step 2 fails, step 1 should be undone (rolled back).
# Otherwise Account A lost money that Account B never received!
#
# session.commit()    -> Save all changes (success)
# session.rollback()  -> Undo all changes since last commit (failure)
#
# Example:
#   try:
#       session.add(new_book)
#       session.commit()
#   except Exception:
#       session.rollback()  # Undo everything if something goes wrong
#       raise               # Re-raise the error

print("=== TRANSACTION DEMO: Rollback ===")
# Let's try adding a book but then undo it
test_book = Book(title="Test Book", author="Test Author", year=2024, rating=1.0)
session.add(test_book)
print(f"  Added 'Test Book' to session (not committed yet)")

# Oops, we changed our mind!
session.rollback()
print(f"  Rolled back! 'Test Book' was NOT saved.")

# Verify it wasn't saved
test = session.query(Book).filter(Book.title == "Test Book").first()
print(f"  Search for 'Test Book': {test}")  # None -- it was rolled back!
print()


# ---- Clean Up ----
session.close()
print("=== Session closed. ===")
print(f"Database saved at: {db_path}")


# --- WHAT JUST HAPPENED? ---
#
# We used SQLAlchemy ORM to do everything we did with raw SQL
# in the previous lesson, but with pure Python:
#
#   RAW SQL                              SQLALCHEMY ORM
#   -------                              --------------
#   CREATE TABLE books (...)             class Book(Base): ...
#   INSERT INTO books VALUES (...)       session.add(Book(...))
#   SELECT * FROM books                  session.query(Book).all()
#   SELECT ... WHERE genre = 'SF'        .filter(Book.genre == "SF")
#   UPDATE books SET rating = 5.0        book.rating = 5.0; session.commit()
#   DELETE FROM books WHERE ...          session.delete(book)
#   ORDER BY rating DESC                 .order_by(Book.rating.desc())
#   LIKE '%pattern%'                     .filter(Book.title.like("%pattern%"))
#
# The ORM approach:
#   + No SQL to write (pure Python)
#   + Database-agnostic (switch from SQLite to PostgreSQL easily)
#   + IDE autocomplete and type checking
#   + Transactions and rollback built in
#   - Slightly more setup than raw SQL
#   - Complex queries can be harder than writing SQL directly

# --- KEY TAKEAWAYS ---
# 1. ORM = Object-Relational Mapping (Python objects <-> database tables).
# 2. Each table is a Python class; each row is a Python object.
# 3. create_engine() connects to the database.
# 4. Base = declarative_base() is the parent class for all models.
# 5. Session is your workspace -- add, query, commit, rollback.
# 6. session.commit() saves changes; session.rollback() undoes them.
# 7. .filter() is WHERE, .order_by() is ORDER BY, .all() fetches results.
# 8. SQLAlchemy works with SQLite, PostgreSQL, MySQL, and more.

# --- TRY IT YOURSELF ---
# 1. Add a "pages" column (Integer) to the Book model and re-run.
# 2. Create an Author model with: id, name, birth_year, country.
# 3. Add 5 authors and query for authors born after 1900.
# 4. Try using .filter() with .in_() -- e.g., Book.genre.in_(["Fantasy", "Romance"])
# 5. Use .order_by() and .limit() to get the top 3 rated books.
# 6. Practice the rollback pattern with a try/except block.
