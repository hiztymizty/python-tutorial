# ============================================
# Capstone: Database Setup
# ============================================
# This file handles the database connection and session management.
#
# Think of it as the "plumbing" that connects your app to the database.
# You set it up once, and every endpoint uses it to talk to the database.
# ============================================

import os
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# ---- Database Configuration ----

# The database file will be created in the same folder as this script.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE_URL = f"sqlite:///{os.path.join(BASE_DIR, 'bookmarks.db')}"

# Create the engine -- the connection to the database.
# connect_args={"check_same_thread": False} is needed for SQLite
# because SQLite normally only allows one thread, but FastAPI uses
# multiple threads.
engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
    echo=False,  # Set to True to see SQL queries in the console
)

# Create a session factory.
# autocommit=False: We control when to save (explicit commit).
# autoflush=False: We control when to sync with the database.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Base class for all models.
Base = declarative_base()


# ---- Database Session Dependency ----
# This function is used by FastAPI's dependency injection system.
# It creates a session, gives it to the endpoint, and closes it
# when the endpoint is done -- even if there's an error.
#
# Analogy: Like checking out a library book -- you borrow it (yield),
# use it, and return it (finally close) no matter what.

def get_db():
    """
    Yield a database session for use in FastAPI endpoints.

    Usage in an endpoint:
        @app.get("/items")
        def get_items(db: Session = Depends(get_db)):
            ...
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


# ---- Create All Tables ----
# This function creates the actual database tables based on your models.
# Call it once when the app starts.

def create_tables():
    """Create all tables in the database."""
    # Import models here to ensure they're registered with Base
    # before we create the tables.
    import models  # noqa: F401
    Base.metadata.create_all(bind=engine)
    print(f"Database ready: {os.path.join(BASE_DIR, 'bookmarks.db')}")
