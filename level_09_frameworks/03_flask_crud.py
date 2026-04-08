# ============================================
# Level 9 - Lesson 3: Building a CRUD API with Flask
# ============================================
# Real-life analogy: Imagine a notebook where you keep
# a list of your favorite books. You can:
#   - ADD a new book (Create)
#   - LOOK UP a book (Read)
#   - CHANGE a book's details (Update)
#   - CROSS OUT a book (Delete)
#
# That's CRUD -- the four basic operations for any data.
# Almost every app you've ever used (Instagram, Spotify,
# Amazon) is just CRUD with a pretty face.
#
# What you'll learn:
# - What CRUD means (Create, Read, Update, Delete)
# - Building a POST endpoint (Create)
# - Building GET endpoints (Read)
# - Building a PUT endpoint (Update)
# - Building a DELETE endpoint (Delete)
# - Using an in-memory list as temporary storage
# - Testing your API with curl or a browser
# ============================================

# NOTE: To run this file:
#   1. Install Flask:  pip install flask
#   2. Run this file:  python 03_flask_crud.py
#   3. Test with curl commands shown below, or use a tool like Postman.
#   4. Press Ctrl+C in the terminal to stop the server.

from flask import Flask, jsonify, request

app = Flask(__name__)


# --- THE CODE ---

# ---- Step 1: Our "Database" (an in-memory list) ----
# In a real app, you'd use an actual database (we'll learn that later).
# For now, we use a simple Python list. Think of it as a notebook
# page that gets erased every time you restart the server.

books = [
    {"id": 1, "title": "The Hobbit", "author": "J.R.R. Tolkien", "year": 1937},
    {"id": 2, "title": "1984", "author": "George Orwell", "year": 1949},
    {"id": 3, "title": "Dune", "author": "Frank Herbert", "year": 1965},
]

# We'll use this counter to assign unique IDs to new books.
next_id = 4


# ---- Step 2: READ All Books (GET /books) ----
# This is the simplest operation. Someone asks "show me all books"
# and we hand them the entire list.
#
# HTTP Method: GET  (just looking, not changing anything)
# URL: /books

@app.route("/books", methods=["GET"])
def get_all_books():
    """Return the full list of books."""
    return jsonify(books)

# jsonify() converts our Python list into JSON format,
# which is the standard language that APIs speak.

# Test it:
#   curl http://127.0.0.1:5000/books
# Or just open http://127.0.0.1:5000/books in your browser!


# ---- Step 3: READ One Book (GET /books/<id>) ----
# Sometimes you don't want ALL books -- just one specific one.
# We use the book's ID to find it.
#
# Analogy: Instead of reading the whole notebook, you flip
# to one specific page.

@app.route("/books/<int:book_id>", methods=["GET"])
def get_one_book(book_id):
    """Return a single book by its ID."""
    # Search through our list for a book with the matching ID
    for book in books:
        if book["id"] == book_id:
            return jsonify(book)

    # If we get here, no book was found with that ID
    return jsonify({"error": "Book not found"}), 404

# <int:book_id> tells Flask:
#   1. Grab the value from the URL
#   2. Convert it to an integer
#   3. Pass it to the function as book_id
#
# The 404 status code means "not found" -- like a missing page.
#
# Test it:
#   curl http://127.0.0.1:5000/books/1     (works -- returns The Hobbit)
#   curl http://127.0.0.1:5000/books/999   (returns error -- not found)


# ---- Step 4: CREATE a New Book (POST /books) ----
# To add a new book, the client sends data in the REQUEST BODY.
# Think of it like filling out a form and submitting it.
#
# HTTP Method: POST  (sending new data to the server)

@app.route("/books", methods=["POST"])
def create_book():
    """Add a new book to the list."""
    global next_id

    # Get the JSON data from the request body
    data = request.get_json()

    # Basic validation -- make sure they sent the required fields
    if not data or "title" not in data or "author" not in data:
        return jsonify({"error": "Missing 'title' or 'author'"}), 400

    # Build the new book dictionary
    new_book = {
        "id": next_id,
        "title": data["title"],
        "author": data["author"],
        "year": data.get("year", None),  # Optional field
    }

    # Add it to our list and increment the ID counter
    books.append(new_book)
    next_id += 1

    # Return the new book with a 201 status code (201 = "Created")
    return jsonify(new_book), 201

# request.get_json() reads the JSON body that the client sent.
# data.get("year", None) tries to get "year" but uses None if it's missing.
# 400 = "Bad Request" (the client sent something wrong)
# 201 = "Created" (we successfully made something new)
#
# Test it:
#   curl -X POST http://127.0.0.1:5000/books \
#        -H "Content-Type: application/json" \
#        -d '{"title": "Neuromancer", "author": "William Gibson", "year": 1984}'


# ---- Step 5: UPDATE a Book (PUT /books/<id>) ----
# To change an existing book, we use PUT. The client sends
# the updated data, and we replace the old values.
#
# Analogy: Erasing a line in your notebook and writing a new one.
#
# HTTP Method: PUT  (replacing/updating existing data)

@app.route("/books/<int:book_id>", methods=["PUT"])
def update_book(book_id):
    """Update an existing book by its ID."""
    data = request.get_json()

    if not data:
        return jsonify({"error": "No data provided"}), 400

    # Find the book
    for book in books:
        if book["id"] == book_id:
            # Update only the fields that were sent
            book["title"] = data.get("title", book["title"])
            book["author"] = data.get("author", book["author"])
            book["year"] = data.get("year", book["year"])
            return jsonify(book)

    return jsonify({"error": "Book not found"}), 404

# data.get("title", book["title"]) means:
#   "Use the new title if provided, otherwise keep the old one."
# This lets clients update just one field without sending everything.
#
# Test it:
#   curl -X PUT http://127.0.0.1:5000/books/1 \
#        -H "Content-Type: application/json" \
#        -d '{"title": "The Hobbit: Revised Edition"}'


# ---- Step 6: DELETE a Book (DELETE /books/<id>) ----
# Remove a book from the list entirely.
#
# Analogy: Ripping a page out of your notebook.
#
# HTTP Method: DELETE  (removing data)

@app.route("/books/<int:book_id>", methods=["DELETE"])
def delete_book(book_id):
    """Delete a book by its ID."""
    for i, book in enumerate(books):
        if book["id"] == book_id:
            deleted_book = books.pop(i)
            return jsonify({"message": f"Deleted '{deleted_book['title']}'"}), 200

    return jsonify({"error": "Book not found"}), 404

# enumerate() gives us both the index (i) and the item (book).
# books.pop(i) removes the item at index i and returns it.
#
# Test it:
#   curl -X DELETE http://127.0.0.1:5000/books/2


# ---- Step 7: A Handy Home Route ----
# Let's add a welcome page that shows the available endpoints.

@app.route("/")
def home():
    """Show available API endpoints."""
    return jsonify({
        "message": "Welcome to the Book API!",
        "endpoints": {
            "GET /books": "List all books",
            "GET /books/<id>": "Get a specific book",
            "POST /books": "Add a new book (send JSON body)",
            "PUT /books/<id>": "Update a book (send JSON body)",
            "DELETE /books/<id>": "Delete a book",
        }
    })


# ---- Run the Server ----
if __name__ == "__main__":
    print("Book API is running!")
    print("Open http://127.0.0.1:5000 in your browser")
    print("Or use the curl commands from the comments above.")
    print("Press Ctrl+C to stop.\n")
    app.run(debug=True)


# --- WHAT JUST HAPPENED? ---
#
# We built a complete CRUD API for managing books:
#
#   C - Create  -> POST   /books        -> Adds a new book
#   R - Read    -> GET    /books        -> Lists all books
#                  GET    /books/<id>   -> Gets one book
#   U - Update  -> PUT    /books/<id>   -> Changes a book
#   D - Delete  -> DELETE /books/<id>   -> Removes a book
#
# The pattern is always the same:
#   1. Define a route with the right HTTP method
#   2. Read any data from the request (URL params or JSON body)
#   3. Do something with your data store (list, database, etc.)
#   4. Return a JSON response with a status code
#
# Status codes we used:
#   200 = OK (everything worked)
#   201 = Created (a new thing was made)
#   400 = Bad Request (the client messed up)
#   404 = Not Found (the thing doesn't exist)
#
# --- FULL TEST SEQUENCE (copy-paste these into your terminal) ---
#
# 1. Get all books:
#    curl http://127.0.0.1:5000/books
#
# 2. Get one book:
#    curl http://127.0.0.1:5000/books/1
#
# 3. Add a book:
#    curl -X POST http://127.0.0.1:5000/books \
#         -H "Content-Type: application/json" \
#         -d '{"title": "Snow Crash", "author": "Neal Stephenson", "year": 1992}'
#
# 4. Update a book:
#    curl -X PUT http://127.0.0.1:5000/books/1 \
#         -H "Content-Type: application/json" \
#         -d '{"year": 2023}'
#
# 5. Delete a book:
#    curl -X DELETE http://127.0.0.1:5000/books/2
#
# 6. Verify the changes:
#    curl http://127.0.0.1:5000/books

# --- KEY TAKEAWAYS ---
# 1. CRUD = Create, Read, Update, Delete -- the four basic data operations.
# 2. Each operation maps to an HTTP method: POST, GET, PUT, DELETE.
# 3. request.get_json() reads JSON data from the client.
# 4. jsonify() sends JSON data back to the client.
# 5. Status codes tell the client what happened (200, 201, 400, 404).
# 6. An in-memory list works for learning, but real apps need a database.

# --- TRY IT YOURSELF ---
# 1. Add a "genre" field to the books.
# 2. Add a GET /books/search?author=Tolkien endpoint that filters by author.
# 3. Add validation: don't allow books with empty titles.
# 4. Add a "rating" field (1-5) and reject invalid ratings.
# 5. Create a second resource (e.g., /authors) with its own CRUD endpoints.
