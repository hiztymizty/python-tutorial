"""
database.py -- Database Connection Setup
=========================================

This file sets up the connection between our Python application and the
SQLite database. Think of it as the "plumbing" that lets our app talk
to the database.

We use SQLAlchemy, which is an ORM (Object-Relational Mapper). An ORM
lets us work with database tables using Python classes instead of writing
raw SQL queries. This makes our code cleaner and more Pythonic.

Key concepts:
- Engine: The core connection to the database (like opening a pipe to it)
- Session: A "conversation" with the database (you open one, do work, close it)
- Base: A parent class that all our database models will inherit from
"""

# ============================================================
# Imports
# ============================================================

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

# ============================================================
# Database URL
# ============================================================

# This tells SQLAlchemy WHERE the database is and WHAT TYPE it is.
# "sqlite:///./tasks.db" means:
#   - sqlite:///  -> Use the SQLite database engine
#   - ./tasks.db  -> Store the database in a file called "tasks.db"
#                    in the current directory
#
# SQLite is perfect for learning because it stores everything in a
# single file -- no need to install a separate database server!

SQLALCHEMY_DATABASE_URL = "sqlite:///./tasks.db"

# ============================================================
# Create the Engine
# ============================================================

# The engine is the starting point for any SQLAlchemy application.
# It manages the connection pool and dialect (how to talk to SQLite).
#
# connect_args={"check_same_thread": False}:
#   This is specific to SQLite. By default, SQLite only allows the
#   thread that created the connection to use it. Since FastAPI uses
#   multiple threads to handle requests, we need to disable this check.
#   (Other databases like PostgreSQL don't need this.)

engine = create_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False}  # Only needed for SQLite
)

# ============================================================
# Create a Session Factory
# ============================================================

# A "session" is like a workspace for database operations. You:
#   1. Open a session
#   2. Add/query/update/delete records
#   3. Commit the changes (save them)
#   4. Close the session
#
# sessionmaker() creates a factory -- a reusable template for
# creating sessions with the same settings.
#
# - autocommit=False: We control when changes are saved (explicit commits)
# - autoflush=False:  We control when pending changes are sent to the DB
# - bind=engine:      Connect sessions to our database engine

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

# ============================================================
# Create the Base Class
# ============================================================

# declarative_base() creates a base class that all our database models
# will inherit from. When a model class inherits from Base, SQLAlchemy
# knows it represents a database table and can automatically create
# the table, map columns, etc.
#
# Example: class Task(Base): ...  tells SQLAlchemy "Task is a table"

Base = declarative_base()

# ============================================================
# Dependency Function for FastAPI
# ============================================================

def get_db():
    """
    Provide a database session to each API request.

    This is a "dependency" function that FastAPI calls automatically
    whenever an endpoint needs a database connection. Here's the flow:

    1. FastAPI calls get_db() when a request comes in
    2. A new database session is created
    3. The session is given to the endpoint function (via `yield`)
    4. The endpoint does its work with the database
    5. After the endpoint finishes (or if an error occurs), the
       `finally` block runs and closes the session

    The `yield` keyword makes this a "generator" -- it pauses the
    function, hands off the session, and resumes later for cleanup.

    Why is this important?
    - Each request gets its own independent session
    - Sessions are always properly closed, even if errors occur
    - This prevents database connection leaks
    """
    # Create a new database session
    db = SessionLocal()
    try:
        # Provide the session to the endpoint
        # (The function pauses here until the endpoint is done)
        yield db
    finally:
        # Always close the session when done, even if there was an error.
        # This frees up the database connection for other requests.
        db.close()
