"""
schemas.py -- Pydantic Schemas (Data Validation)
==================================================

This file defines Pydantic "schemas" (also called "models" in Pydantic,
but we call them "schemas" to avoid confusion with SQLAlchemy models).

What's the difference between schemas and models?
- SQLAlchemy models (models.py): Define the DATABASE structure
  (what's stored in the database)
- Pydantic schemas (this file): Define the API structure
  (what data comes IN from requests and goes OUT in responses)

Pydantic schemas serve three purposes:
1. VALIDATION: Automatically check that incoming data is correct
   (e.g., title must be a string, not a number)
2. SERIALIZATION: Convert Python objects to JSON for API responses
3. DOCUMENTATION: FastAPI uses these to generate interactive API docs

Why separate schemas from models?
- You might not want to expose all database fields in the API
- The data you RECEIVE (create/update) differs from what you SEND (response)
- Validation rules for input may differ from database constraints
"""

# ============================================================
# Imports
# ============================================================

from pydantic import BaseModel
from datetime import datetime
from typing import Optional

# ============================================================
# TaskCreate Schema -- For Creating New Tasks
# ============================================================

class TaskCreate(BaseModel):
    """
    Schema for creating a new task (incoming POST request body).

    When someone sends a POST request to create a task, the request
    body must match this schema. Pydantic will automatically:
    - Validate that 'title' is provided and is a string
    - Accept an optional 'description'
    - Reject any request that doesn't match (returns a clear error)

    Example valid JSON request body:
        {"title": "Buy groceries", "description": "Milk, eggs, bread"}
        {"title": "Walk the dog"}  <-- description is optional

    Example INVALID request body (Pydantic will reject these):
        {}                         <-- missing required 'title'
        {"title": 123}             <-- title must be a string
    """

    # title is REQUIRED -- every task needs a name.
    # Just declaring it as 'str' (without a default) makes it required.
    title: str

    # description is OPTIONAL -- defaults to None if not provided.
    # Optional[str] means "this can be a string OR None".
    description: Optional[str] = None


# ============================================================
# TaskUpdate Schema -- For Updating Existing Tasks
# ============================================================

class TaskUpdate(BaseModel):
    """
    Schema for updating an existing task (incoming PUT request body).

    All fields are OPTIONAL here because you might want to update
    just one field without changing the others. For example:
    - Mark a task as completed: {"completed": true}
    - Change just the title: {"title": "New title"}
    - Update everything: {"title": "New", "description": "Desc", "completed": true}

    Example valid JSON request bodies:
        {"completed": true}
        {"title": "Updated title"}
        {"title": "New title", "description": "New desc", "completed": false}
    """

    # All fields are Optional -- you only need to send the fields
    # you want to change. Fields you don't include stay the same.
    title: Optional[str] = None
    description: Optional[str] = None
    completed: Optional[bool] = None


# ============================================================
# TaskResponse Schema -- For API Responses
# ============================================================

class TaskResponse(BaseModel):
    """
    Schema for task data sent back in API responses.

    This defines what task data looks like when the API sends it
    back to the client (frontend). It includes ALL fields, including
    the auto-generated ones (id, created_at) that the user doesn't
    set themselves.

    Example JSON response:
    {
        "id": 1,
        "title": "Buy groceries",
        "description": "Milk, eggs, bread",
        "completed": false,
        "created_at": "2024-01-15T10:30:00"
    }
    """

    id: int
    title: str
    description: Optional[str] = None
    completed: bool
    created_at: datetime

    class Config:
        """
        Pydantic configuration for this schema.

        from_attributes = True (formerly called 'orm_mode' in Pydantic v1)
        tells Pydantic to read data from SQLAlchemy model attributes,
        not just dictionaries.

        Without this, Pydantic would expect a dict like:
            {"id": 1, "title": "Buy groceries", ...}

        With this, Pydantic can also read from an ORM object like:
            task.id, task.title, task.description, ...

        This is essential because our FastAPI endpoints return SQLAlchemy
        model objects, and Pydantic needs to convert them to JSON.
        """
        from_attributes = True  # Allows reading data from ORM model objects
