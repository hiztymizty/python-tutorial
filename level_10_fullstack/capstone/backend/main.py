"""
main.py -- FastAPI Application (The Backend Server)
=====================================================

This is the heart of the backend. It creates the FastAPI web server
and defines all the API "endpoints" (URLs that the frontend can call).

Think of this file as a restaurant's menu and kitchen combined:
- Each endpoint is like a menu item (what you can order)
- The function body is the kitchen (how the order is prepared)
- The response is the finished dish (what you get back)

API endpoints in this file:
    GET    /            --> Welcome message and link to docs
    GET    /tasks       --> Get all tasks (with optional filter)
    POST   /tasks       --> Create a new task
    GET    /tasks/{id}  --> Get one specific task
    PUT    /tasks/{id}  --> Update a task
    DELETE /tasks/{id}  --> Delete a task
"""

# ============================================================
# Imports
# ============================================================

from fastapi import FastAPI, Depends, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import Optional

# Import our own modules:
# - database: connection setup and the get_db dependency
# - models: SQLAlchemy model (the Task table)
# - schemas: Pydantic schemas (request/response shapes)
from database import engine, get_db, Base
from models import Task
from schemas import TaskCreate, TaskUpdate, TaskResponse

# ============================================================
# Create Database Tables
# ============================================================

# This line tells SQLAlchemy to look at all models that inherit from
# Base (our Task model) and create the corresponding tables in the
# database if they don't already exist.
#
# It's safe to call this every time the app starts -- it won't
# overwrite existing tables or data. It only creates tables that
# are missing.

Base.metadata.create_all(bind=engine)

# ============================================================
# Create the FastAPI Application
# ============================================================

# FastAPI() creates the web application. The title and description
# appear in the auto-generated documentation at /docs.

app = FastAPI(
    title="Task Manager API",
    description="A simple task manager API built with FastAPI and SQLAlchemy. "
                "This is the capstone project for Level 10: Full-Stack Development.",
    version="1.0.0"
)

# ============================================================
# Configure CORS (Cross-Origin Resource Sharing)
# ============================================================

# CORS is a security feature built into web browsers. By default,
# a webpage at http://localhost:5173 (our React frontend) is NOT
# allowed to make requests to http://localhost:8000 (our API)
# because they're on different "origins" (different ports).
#
# This middleware tells the browser: "It's OK, I trust requests
# from these origins." Without this, every API call from our
# frontend would be blocked by the browser!
#
# In production, you'd list only your actual domain instead of
# allowing everything with ["*"].

app.add_middleware(
    CORSMiddleware,
    # Which origins (websites) are allowed to call our API:
    allow_origins=[
        "http://localhost:5173",   # Vite dev server (React frontend)
        "http://localhost:3000",   # Alternative dev server port
    ],
    # Allow cookies and authentication headers:
    allow_credentials=True,
    # Allow all HTTP methods (GET, POST, PUT, DELETE, etc.):
    allow_methods=["*"],
    # Allow all headers in requests:
    allow_headers=["*"],
)

# ============================================================
# Root Endpoint
# ============================================================

@app.get("/")
def read_root():
    """
    Root endpoint -- a welcome message.

    When someone visits http://localhost:8000/ in their browser,
    they'll see this JSON response. It's a helpful landing page
    that tells developers where to find the API documentation.

    Returns:
        dict: A welcome message and link to the docs page.
    """
    return {
        "message": "Task Manager API",
        "docs": "/docs"
    }

# ============================================================
# GET /tasks -- List All Tasks
# ============================================================

@app.get("/tasks", response_model=list[TaskResponse])
def get_tasks(
    completed: Optional[bool] = Query(
        default=None,
        description="Filter tasks by completion status. "
                    "Use true for completed, false for active, "
                    "or omit for all tasks."
    ),
    db: Session = Depends(get_db)
):
    """
    Get a list of all tasks, with optional filtering.

    This endpoint returns all tasks from the database. You can
    optionally filter by completion status using a query parameter:

        GET /tasks           --> All tasks
        GET /tasks?completed=true  --> Only completed tasks
        GET /tasks?completed=false --> Only active (incomplete) tasks

    How it works:
    1. Start building a database query for all tasks
    2. If a 'completed' filter was provided, add a WHERE clause
    3. Execute the query and return the results

    Parameters:
        completed: Optional boolean query parameter to filter tasks.
        db: Database session (automatically injected by FastAPI).

    Returns:
        list[TaskResponse]: A list of task objects as JSON.
    """
    # Start with a base query that selects all tasks.
    # This is like: SELECT * FROM tasks
    query = db.query(Task)

    # If the user provided a 'completed' filter, narrow down the results.
    # This adds a WHERE clause: SELECT * FROM tasks WHERE completed = true/false
    if completed is not None:
        query = query.filter(Task.completed == completed)

    # .all() executes the query and returns all matching rows as a list
    # of Task objects. SQLAlchemy automatically maps database rows to
    # Python objects.
    tasks = query.all()
    return tasks

# ============================================================
# POST /tasks -- Create a New Task
# ============================================================

@app.post("/tasks", response_model=TaskResponse, status_code=201)
def create_task(task: TaskCreate, db: Session = Depends(get_db)):
    """
    Create a new task.

    The frontend sends a JSON body like:
        {"title": "Buy groceries", "description": "Milk and eggs"}

    FastAPI automatically:
    1. Parses the JSON request body
    2. Validates it against the TaskCreate schema
    3. Passes it to this function as a TaskCreate object

    If validation fails (e.g., missing title), FastAPI automatically
    returns a 422 error with details about what went wrong.

    Parameters:
        task: The task data from the request body (validated by Pydantic).
        db: Database session (automatically injected by FastAPI).

    Returns:
        TaskResponse: The newly created task (including its auto-generated id).
    """
    # Create a new Task model instance from the validated data.
    # task.model_dump() converts the Pydantic schema to a dictionary:
    #   {"title": "Buy groceries", "description": "Milk and eggs"}
    # The ** operator "unpacks" the dict into keyword arguments:
    #   Task(title="Buy groceries", description="Milk and eggs")
    db_task = Task(**task.model_dump())

    # Add the new task to the session (stages it for insertion).
    # This is like putting an item in your shopping cart -- it's not
    # purchased (committed) yet.
    db.add(db_task)

    # Commit the session to save the change to the database.
    # This actually executes the INSERT statement.
    db.commit()

    # Refresh the object to load auto-generated values from the database
    # (like the id and created_at fields that the database sets).
    db.refresh(db_task)

    # Return the newly created task. FastAPI will serialize it to JSON
    # using the TaskResponse schema.
    return db_task

# ============================================================
# GET /tasks/{task_id} -- Get a Single Task
# ============================================================

@app.get("/tasks/{task_id}", response_model=TaskResponse)
def get_task(task_id: int, db: Session = Depends(get_db)):
    """
    Get a single task by its ID.

    The {task_id} in the URL is a "path parameter". When someone
    requests GET /tasks/5, FastAPI extracts 5 and passes it as
    the task_id argument.

    Parameters:
        task_id: The ID of the task to retrieve (from the URL path).
        db: Database session (automatically injected by FastAPI).

    Returns:
        TaskResponse: The task data as JSON.

    Raises:
        HTTPException 404: If no task with that ID exists.
    """
    # Query the database for a task with the given ID.
    # .filter() adds a WHERE clause: WHERE id = task_id
    # .first() returns the first match, or None if no match found.
    task = db.query(Task).filter(Task.id == task_id).first()

    # If no task was found, return a 404 "Not Found" error.
    # HTTPException stops execution and sends an error response.
    if task is None:
        raise HTTPException(
            status_code=404,
            detail=f"Task with id {task_id} not found"
        )

    return task

# ============================================================
# PUT /tasks/{task_id} -- Update a Task
# ============================================================

@app.put("/tasks/{task_id}", response_model=TaskResponse)
def update_task(task_id: int, task_update: TaskUpdate, db: Session = Depends(get_db)):
    """
    Update an existing task.

    This endpoint lets you change any field of a task:
    - Toggle completed status: {"completed": true}
    - Change the title: {"title": "New title"}
    - Update multiple fields: {"title": "New", "completed": true}

    Only the fields you include in the request body will be updated.
    Fields you don't include will stay the same (thanks to the
    exclude_unset=True option in model_dump).

    Parameters:
        task_id: The ID of the task to update (from the URL path).
        task_update: The fields to update (from the request body).
        db: Database session (automatically injected by FastAPI).

    Returns:
        TaskResponse: The updated task data as JSON.

    Raises:
        HTTPException 404: If no task with that ID exists.
    """
    # First, find the existing task in the database.
    task = db.query(Task).filter(Task.id == task_id).first()

    # If the task doesn't exist, return a 404 error.
    if task is None:
        raise HTTPException(
            status_code=404,
            detail=f"Task with id {task_id} not found"
        )

    # Convert the update data to a dictionary, excluding any fields
    # that weren't provided in the request.
    #
    # exclude_unset=True is the key here:
    #   If the request is {"completed": true}, update_data will be
    #   {"completed": True} -- only the fields that were actually sent.
    #   Fields like title and description are excluded because they
    #   weren't in the request, so they won't be changed.
    update_data = task_update.model_dump(exclude_unset=True)

    # Loop through the provided fields and update the task object.
    # setattr(task, "completed", True) is the same as task.completed = True
    for field, value in update_data.items():
        setattr(task, field, value)

    # Commit the changes to the database (executes an UPDATE statement).
    db.commit()

    # Refresh to get the latest data from the database.
    db.refresh(task)

    return task

# ============================================================
# DELETE /tasks/{task_id} -- Delete a Task
# ============================================================

@app.delete("/tasks/{task_id}")
def delete_task(task_id: int, db: Session = Depends(get_db)):
    """
    Delete a task permanently.

    Once deleted, the task cannot be recovered. The endpoint returns
    a confirmation message.

    Parameters:
        task_id: The ID of the task to delete (from the URL path).
        db: Database session (automatically injected by FastAPI).

    Returns:
        dict: A confirmation message.

    Raises:
        HTTPException 404: If no task with that ID exists.
    """
    # Find the task to delete.
    task = db.query(Task).filter(Task.id == task_id).first()

    # If it doesn't exist, return a 404 error.
    if task is None:
        raise HTTPException(
            status_code=404,
            detail=f"Task with id {task_id} not found"
        )

    # Delete the task from the session and commit.
    # db.delete() stages the deletion, db.commit() executes it.
    db.delete(task)
    db.commit()

    # Return a success message. We include the deleted task's info
    # so the frontend knows which task was removed.
    return {
        "message": f"Task '{task.title}' (id={task_id}) deleted successfully"
    }
