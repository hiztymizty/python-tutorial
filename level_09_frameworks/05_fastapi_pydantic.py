# ============================================
# Level 9 - Lesson 5: FastAPI + Pydantic
# ============================================
# Real-life analogy: Pydantic is like a strict form checker
# at a government office. You fill out a form, and before
# they accept it, the clerk checks:
#   - "Did you fill in your name?" (required field)
#   - "Is this a valid email?" (type validation)
#   - "Age must be a number, not 'twenty'!" (type coercion)
#   - "Phone number must be 10 digits." (custom validation)
#
# Without Pydantic, your API would accept ANY garbage data
# and crash later. With Pydantic, bad data gets rejected
# BEFORE it reaches your code.
#
# What you'll learn:
# - What Pydantic is and why it matters
# - Creating models with BaseModel
# - Request body validation
# - Response models
# - Optional fields and default values
# - Nested models
# - How Pydantic and FastAPI work together
# ============================================

# NOTE: To run this file:
#   1. Install:  pip install fastapi uvicorn pydantic
#      (Pydantic comes with FastAPI, but good to know it exists separately)
#   2. Run:      uvicorn 05_fastapi_pydantic:app --reload
#   3. Open docs: http://127.0.0.1:8000/docs
#   4. Press Ctrl+C to stop.

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


# --- THE CODE ---

app = FastAPI(
    title="Pydantic Demo API",
    description="Learning data validation with Pydantic models",
)


# ---- Step 1: Your First Pydantic Model ----
# A Pydantic model defines what your data SHOULD look like.
# Think of it as a blueprint or a form template.

class Book(BaseModel):
    title: str
    author: str
    year: int
    rating: float

# That's it! This simple class does SO much:
#   - "title" must be a string
#   - "author" must be a string
#   - "year" must be an integer
#   - "rating" must be a float (or int -- Pydantic will convert it)
#
# If someone sends {"title": 123, "author": "Bob", "year": "abc", "rating": 4.5}
# Pydantic will:
#   - Convert title 123 to "123" (int -> str is fine)
#   - Keep author as "Bob"
#   - REJECT year "abc" (can't become an int)
#   - Keep rating as 4.5

# Let's see Pydantic in action (not a web endpoint, just Python):
#
# valid_book = Book(title="Dune", author="Frank Herbert", year=1965, rating=4.8)
# print(valid_book)           # title='Dune' author='Frank Herbert' year=1965 rating=4.8
# print(valid_book.title)     # Dune
# print(valid_book.model_dump())  # {'title': 'Dune', 'author': 'Frank Herbert', ...}
#
# invalid_book = Book(title="Dune", author="Frank Herbert", year="not_a_number", rating=4.8)
# ^ This will raise a ValidationError!


# ---- Step 2: Optional Fields and Defaults ----
# Not every field should be required. Some have defaults,
# and some are truly optional.

class BookCreate(BaseModel):
    title: str
    author: str
    year: int
    rating: float = 0.0                # Default value of 0.0
    genre: str = "Unknown"             # Default value of "Unknown"
    description: Optional[str] = None  # Optional, defaults to None

# Breaking it down:
#   title: str                         -> Required, must be a string
#   rating: float = 0.0                -> Optional, defaults to 0.0
#   description: Optional[str] = None  -> Optional, can be str or None
#
# Analogy: On a form, some fields have a red asterisk (*) meaning
# required, and others say "optional" in gray text.


# ---- Step 3: Field Validation with Field() ----
# You can add extra rules using Field().

class BookValidated(BaseModel):
    title: str = Field(..., min_length=1, max_length=200, examples=["Dune"])
    author: str = Field(..., min_length=1, max_length=100, examples=["Frank Herbert"])
    year: int = Field(..., ge=1000, le=2030, examples=[1965])
    rating: float = Field(default=0.0, ge=0.0, le=5.0, examples=[4.5])
    genre: str = Field(default="Unknown", examples=["Science Fiction"])
    description: Optional[str] = Field(default=None, max_length=1000)

# Field(...) means "required" (the ... is a special Python value called Ellipsis).
# ge = "greater than or equal to" (minimum)
# le = "less than or equal to" (maximum)
# min_length / max_length = string length limits
# examples = shown in the auto docs
#
# Now if someone sends rating=6.0, they get:
#   {"detail": [{"msg": "ensure this value is less than or equal to 5.0"}]}
#
# The form checker caught the mistake!


# ---- Step 4: Separate Models for Different Purposes ----
# It's common to have different models for creating vs. reading data.
# Why? Because when you CREATE a book, you don't send the ID --
# the server assigns it. But when you READ a book, it HAS an ID.

class BookResponse(BaseModel):
    id: int
    title: str
    author: str
    year: int
    rating: float
    genre: str
    description: Optional[str] = None
    created_at: str

# BookValidated = what the client SENDS (no id, no created_at)
# BookResponse  = what the server RETURNS (has id and created_at)
#
# Analogy: When you fill out a job application (Create model),
# you don't write your employee ID. But your employee badge
# (Response model) has the ID that HR assigned to you.


# ---- Step 5: Using Models in FastAPI Endpoints ----

# Our in-memory "database"
books_db: list[dict] = []
next_id = 1


@app.post("/books", response_model=BookResponse, status_code=201)
def create_book(book: BookValidated):
    """
    Create a new book.
    FastAPI will:
    1. Read the JSON body from the request
    2. Validate it against BookValidated
    3. Reject it with clear errors if validation fails
    4. Pass the valid data to this function as 'book'
    """
    global next_id

    book_dict = book.model_dump()      # Convert Pydantic model to dictionary
    book_dict["id"] = next_id
    book_dict["created_at"] = datetime.now().isoformat()
    next_id += 1

    books_db.append(book_dict)
    return book_dict

# The magic is in this line:
#   def create_book(book: BookValidated):
#
# FastAPI sees the type hint "BookValidated" and automatically:
#   1. Reads the JSON request body
#   2. Validates every field against BookValidated rules
#   3. Returns a 422 error with details if validation fails
#   4. Converts the valid data into a BookValidated object
#
# response_model=BookResponse tells FastAPI:
#   "The response will look like BookResponse" -- shown in docs.


@app.get("/books", response_model=list[BookResponse])
def list_books():
    """Return all books."""
    return books_db


@app.get("/books/{book_id}", response_model=BookResponse)
def get_book(book_id: int):
    """Get a single book by ID."""
    for book in books_db:
        if book["id"] == book_id:
            return book
    raise HTTPException(status_code=404, detail="Book not found")

# HTTPException is FastAPI's way of returning error responses.
# It automatically formats the error as JSON:
#   {"detail": "Book not found"}


# ---- Step 6: Update Model (Partial Updates) ----
# For updates, all fields should be optional -- you might only
# want to change the rating without re-sending everything.

class BookUpdate(BaseModel):
    title: Optional[str] = Field(default=None, min_length=1, max_length=200)
    author: Optional[str] = Field(default=None, min_length=1, max_length=100)
    year: Optional[int] = Field(default=None, ge=1000, le=2030)
    rating: Optional[float] = Field(default=None, ge=0.0, le=5.0)
    genre: Optional[str] = None
    description: Optional[str] = Field(default=None, max_length=1000)


@app.put("/books/{book_id}", response_model=BookResponse)
def update_book(book_id: int, book_update: BookUpdate):
    """Update a book. Send only the fields you want to change."""
    for book in books_db:
        if book["id"] == book_id:
            # model_dump(exclude_unset=True) only includes fields
            # that were actually sent in the request
            update_data = book_update.model_dump(exclude_unset=True)
            for key, value in update_data.items():
                book[key] = value
            return book
    raise HTTPException(status_code=404, detail="Book not found")

# exclude_unset=True is the key here. If the client sends:
#   {"rating": 4.9}
# Then update_data will be {"rating": 4.9} -- only the rating.
# All other fields stay unchanged. Very clean!


@app.delete("/books/{book_id}")
def delete_book(book_id: int):
    """Delete a book by ID."""
    for i, book in enumerate(books_db):
        if book["id"] == book_id:
            books_db.pop(i)
            return {"message": f"Book {book_id} deleted"}
    raise HTTPException(status_code=404, detail="Book not found")


# ---- Step 7: Nested Models ----
# Models can contain other models, like Russian nesting dolls.

class Address(BaseModel):
    street: str
    city: str
    state: str
    zip_code: str


class Author(BaseModel):
    name: str
    email: Optional[str] = None
    address: Optional[Address] = None  # A model INSIDE a model!
    books_written: list[str] = []      # A list of strings


@app.post("/authors")
def create_author(author: Author):
    """Create an author with nested address data."""
    return {
        "message": f"Author '{author.name}' created!",
        "data": author.model_dump(),
    }

# You can send nested JSON like:
# {
#   "name": "Frank Herbert",
#   "email": "frank@arrakis.com",
#   "address": {
#     "street": "123 Desert Lane",
#     "city": "Arrakeen",
#     "state": "CA",
#     "zip_code": "90210"
#   },
#   "books_written": ["Dune", "Dune Messiah"]
# }
#
# Pydantic validates EVERYTHING -- including the nested address!


# ---- Run with Python ----
if __name__ == "__main__":
    import uvicorn
    print("Pydantic Demo API running!")
    print("Docs: http://127.0.0.1:8000/docs")
    uvicorn.run("05_fastapi_pydantic:app", host="127.0.0.1", port=8000, reload=True)


# --- WHAT JUST HAPPENED? ---
#
# We learned how Pydantic works with FastAPI to validate data:
#
# 1. DEFINE MODELS -- Python classes that inherit from BaseModel
#    class Book(BaseModel):
#        title: str
#        year: int
#
# 2. USE TYPE HINTS -- str, int, float, bool, Optional, list, etc.
#    FastAPI + Pydantic read these hints and enforce them.
#
# 3. ADD CONSTRAINTS -- Field() for min/max, length limits, etc.
#    rating: float = Field(ge=0.0, le=5.0)
#
# 4. SEPARATE MODELS FOR DIFFERENT PURPOSES
#    BookCreate  -> what the client sends (no id)
#    BookResponse -> what the server returns (has id)
#    BookUpdate  -> all fields optional (partial updates)
#
# 5. NEST MODELS -- models inside models for complex data
#    address: Address  (Address is another BaseModel)
#
# The flow:
#   Client sends JSON -> Pydantic validates -> Your code runs
#                     OR
#   Client sends bad JSON -> Pydantic rejects -> 422 error returned
#
# You never have to write "if 'title' not in data" again!

# --- KEY TAKEAWAYS ---
# 1. Pydantic models define and validate the shape of your data.
# 2. Type hints (str, int, float, Optional) are automatically enforced.
# 3. Field() adds extra rules like min/max values and string lengths.
# 4. Use different models for Create, Read, and Update operations.
# 5. model_dump() converts a Pydantic model to a dictionary.
# 6. model_dump(exclude_unset=True) only includes fields the client sent.
# 7. FastAPI returns a 422 error with clear messages for invalid data.
# 8. Models can be nested (a model field can be another model).

# --- TRY IT YOURSELF ---
# 1. Create a "Movie" model with title, director, year, and rating.
#    Add Field() validation: year between 1888-2030, rating 0-10.
# 2. Create separate MovieCreate, MovieResponse, and MovieUpdate models.
# 3. Build full CRUD endpoints for movies.
# 4. Add a nested "Review" model inside Movie (reviewer name, comment, score).
# 5. Visit /docs and test your validation -- try sending bad data!
