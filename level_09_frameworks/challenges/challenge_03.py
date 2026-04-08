# ============================================
# Level 9 - Challenge 3: Flask CRUD To-Do List API
# ============================================
# Build a complete CRUD API for a to-do list using Flask.
#
# Skills tested:
# - Flask routes with different HTTP methods
# - Handling JSON request bodies
# - In-memory data storage
# - Status codes
# - Error handling
# ============================================

# INSTRUCTIONS:
# Build a Flask API with these endpoints:
#
# GET    /todos          -> Return all todos
# GET    /todos/<id>     -> Return one todo (or 404)
# POST   /todos          -> Create a new todo
#                           Body: {"task": "...", "done": false}
#                           Return: the new todo with id, status 201
# PUT    /todos/<id>     -> Update a todo (or 404)
#                           Body: {"task": "...", "done": true}
#                           Return: the updated todo
# DELETE /todos/<id>     -> Delete a todo (or 404)
#                           Return: {"message": "Deleted: <task>"}
#
# Each todo should look like:
#   {"id": 1, "task": "Buy groceries", "done": false}
#
# Error cases:
#   - POST with no "task" field -> 400 with error message
#   - GET/PUT/DELETE with non-existent id -> 404 with error message
#
# To test:
#   1. Run: python challenge_03.py
#   2. Use curl or Postman to test each endpoint
#   3. Test the error cases too!

# Install first: pip install flask

from flask import Flask, jsonify, request

app = Flask(__name__)

# Your in-memory "database"
todos = [
    {"id": 1, "task": "Buy groceries", "done": False},
    {"id": 2, "task": "Walk the dog", "done": True},
]
next_id = 3


# ---- GET /todos (list all) ----
# YOUR CODE HERE


# ---- GET /todos/<id> (get one) ----
# YOUR CODE HERE


# ---- POST /todos (create) ----
# YOUR CODE HERE
# Remember:
#   - Use request.get_json() to get the body
#   - Validate that "task" is present
#   - Return 201 for success, 400 for bad input


# ---- PUT /todos/<id> (update) ----
# YOUR CODE HERE
# Remember:
#   - Use .get() to only update provided fields
#   - Return 404 if not found


# ---- DELETE /todos/<id> (delete) ----
# YOUR CODE HERE


# ---- Run the app ----
if __name__ == "__main__":
    print("Todo API running!")
    print("Test with curl:")
    print('  curl http://127.0.0.1:5000/todos')
    print('  curl http://127.0.0.1:5000/todos/1')
    print('  curl -X POST http://127.0.0.1:5000/todos \\')
    print('       -H "Content-Type: application/json" \\')
    print('       -d \'{"task": "New todo"}\'')
    print('  curl -X PUT http://127.0.0.1:5000/todos/1 \\')
    print('       -H "Content-Type: application/json" \\')
    print('       -d \'{"done": true}\'')
    print('  curl -X DELETE http://127.0.0.1:5000/todos/1')
    app.run(debug=True)
