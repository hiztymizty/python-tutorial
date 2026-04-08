"""
models.py -- SQLAlchemy Database Models
========================================

This file defines the "shape" of our database tables using Python classes.
Each class here represents one table in the database, and each attribute
represents a column in that table.

This is the power of an ORM (Object-Relational Mapper):
- Instead of writing SQL like: CREATE TABLE tasks (id INTEGER PRIMARY KEY, ...)
- We write a Python class: class Task(Base): id = Column(Integer, ...)

SQLAlchemy then handles translating between Python objects and database rows.
When you create a Task object in Python, SQLAlchemy knows how to INSERT a
row into the database. When you query the database, SQLAlchemy gives you
back Task objects.
"""

# ============================================================
# Imports
# ============================================================

from sqlalchemy import Column, Integer, String, Boolean, DateTime
from datetime import datetime

# Import the Base class we created in database.py.
# All models must inherit from this Base class so SQLAlchemy
# knows they represent database tables.
from database import Base

# ============================================================
# Task Model
# ============================================================

class Task(Base):
    """
    Represents a task in our task manager.

    This class defines the 'tasks' table in the database.
    Each instance of this class represents one row (one task).

    Database table structure:
    ┌────┬─────────────┬──────────────────┬───────────┬─────────────────────┐
    │ id │ title       │ description      │ completed │ created_at          │
    ├────┼─────────────┼──────────────────┼───────────┼─────────────────────┤
    │  1 │ Buy groceries│ Milk and eggs   │ False     │ 2024-01-15 10:30:00 │
    │  2 │ Learn Python │ Finish Level 10 │ False     │ 2024-01-15 11:00:00 │
    │  3 │ Walk the dog │ None            │ True      │ 2024-01-15 09:00:00 │
    └────┴─────────────┴──────────────────┴───────────┴─────────────────────┘
    """

    # __tablename__ tells SQLAlchemy what to name the actual database table.
    # Without this, it would use the class name ("Task") -- we prefer lowercase
    # plural ("tasks") which is a common database convention.
    __tablename__ = "tasks"

    # ---- Column Definitions ----
    # Each Column() call defines one column in the database table.
    # The first argument is the data type, and keyword arguments set constraints.

    # id: A unique number that identifies each task.
    # - Integer: Stores whole numbers (1, 2, 3, ...)
    # - primary_key=True: This is the main identifier for each row.
    #   No two tasks can have the same id.
    # - index=True: Creates a database index for faster lookups by id.
    # - autoincrement: SQLite automatically assigns the next number
    #   (1, 2, 3, ...) when you create a new task.
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)

    # title: The name/title of the task (e.g., "Buy groceries").
    # - String: Stores text data
    # - nullable=False: This field is REQUIRED -- you can't create a task
    #   without a title. The database will reject it.
    # - index=True: Creates an index for faster searching by title.
    title = Column(String, nullable=False, index=True)

    # description: Optional extra details about the task.
    # - String: Stores text data
    # - nullable=True: This field is OPTIONAL -- it can be empty/None.
    #   Not every task needs a description.
    description = Column(String, nullable=True)

    # completed: Whether the task is done or not.
    # - Boolean: Stores True or False
    # - default=False: New tasks start as "not completed".
    #   You don't need to specify this when creating a task.
    completed = Column(Boolean, default=False)

    # created_at: When the task was created.
    # - DateTime: Stores date and time information
    # - default=datetime.utcnow: Automatically set to the current time
    #   when a new task is created. Note: we pass the function itself
    #   (without parentheses) so it's called at creation time, not
    #   when the module loads.
    created_at = Column(DateTime, default=datetime.utcnow)

    def __repr__(self):
        """
        String representation of a Task object.

        This is useful for debugging -- when you print a Task object,
        you'll see something like: <Task(id=1, title='Buy groceries', completed=False)>
        instead of a cryptic memory address.
        """
        return f"<Task(id={self.id}, title='{self.title}', completed={self.completed})>"
