# ============================================
# Level 9 - Lesson 4: FastAPI Basics
# ============================================
# Real-life analogy: If Flask is a reliable food truck,
# FastAPI is the food truck's smarter cousin who also:
#   - Automatically prints a beautiful menu (auto docs)
#   - Checks every order before cooking (type validation)
#   - Serves food twice as fast (async support)
#   - Speaks every language (modern Python type hints)
#
# FastAPI is a modern Python web framework that's incredibly
# fast to develop with and fast to run. It was created in 2018
# and has quickly become one of the most popular Python frameworks.
#
# What you'll learn:
# - What FastAPI is and why developers love it
# - Installing FastAPI and Uvicorn
# - Creating a "Hello World" FastAPI app
# - Running your app with uvicorn
# - Automatic interactive docs at /docs
# - Path parameters with type validation
# - Query parameters
# - How FastAPI compares to Flask
# ============================================

# NOTE: To run this file:
#   1. Install:  pip install fastapi uvicorn
#   2. Run:      uvicorn 04_fastapi_basics:app --reload
#      (NOT "python 04_fastapi_basics.py" -- see Step 2 below)
#   3. Open your browser to: http://127.0.0.1:8000
#   4. Visit the auto-docs at: http://127.0.0.1:8000/docs
#   5. Press Ctrl+C in the terminal to stop the server.

from fastapi import FastAPI


# --- THE CODE ---

# ---- Step 1: Create the FastAPI App ----
# Just like Flask, we start by creating an app object.
# But FastAPI adds superpowers out of the box.

app = FastAPI(
    title="My First FastAPI App",
    description="Learning FastAPI, one endpoint at a time!",
    version="1.0.0",
)

# Those extra parameters (title, description, version) automatically
# show up in the interactive docs. Flask can't do that without plugins.


# ---- Step 2: Why Uvicorn? ----
# Flask has a built-in development server. FastAPI doesn't.
# Instead, FastAPI uses UVICORN -- a lightning-fast server.
#
# Think of it this way:
#   - FastAPI = the chef (handles your code)
#   - Uvicorn = the kitchen (runs the chef)
#
# Run command: uvicorn 04_fastapi_basics:app --reload
#
#   04_fastapi_basics  = this filename (without .py)
#   app                = the FastAPI() object above
#   --reload           = auto-restart when you change code (dev only)
#
# Alternatively, you can add this at the bottom of the file to run
# it with: python 04_fastapi_basics.py
# (see the very bottom of this file)


# ---- Step 3: Hello World ----
# FastAPI uses decorators just like Flask, but the HTTP method
# is part of the decorator name.

@app.get("/")
def home():
    """Welcome page -- also shows up in the auto docs!"""
    return {"message": "Hello, World!", "framework": "FastAPI"}

# Notice the differences from Flask:
#   Flask:   @app.route("/", methods=["GET"])
#   FastAPI: @app.get("/")
#
# Also, we return a plain dictionary -- FastAPI automatically
# converts it to JSON. No jsonify() needed!


# ---- Step 4: Automatic Interactive Docs ----
# This is FastAPI's superpower. Without writing ANY extra code,
# you get two sets of interactive documentation:
#
#   http://127.0.0.1:8000/docs      -> Swagger UI (pretty, interactive)
#   http://127.0.0.1:8000/redoc     -> ReDoc (clean, readable)
#
# You can TEST your API directly from the docs page!
# Click "Try it out", fill in parameters, and hit "Execute".
#
# Analogy: Imagine if every restaurant automatically generated
# a beautiful menu with photos and allergen info. That's /docs.


# ---- Step 5: Path Parameters with Type Validation ----
# Path parameters work like Flask's URL parameters, but with
# automatic type checking using Python type hints.

@app.get("/items/{item_id}")
def get_item(item_id: int):
    """Get an item by its ID. The ID must be an integer."""
    return {"item_id": item_id, "name": f"Item #{item_id}"}

# See that "item_id: int"? That's a Python type hint.
# FastAPI uses it to:
#   1. Automatically validate that item_id is an integer
#   2. Convert the string from the URL to an actual int
#   3. Show the type in the docs
#   4. Return a clear error if someone sends a non-integer
#
# Try these:
#   http://127.0.0.1:8000/items/42     -> Works! Returns item 42
#   http://127.0.0.1:8000/items/hello  -> Error! "hello" is not an int
#
# In Flask, you'd have to handle that validation yourself.


# ---- Step 6: Multiple Path Parameters ----

@app.get("/users/{user_id}/posts/{post_id}")
def get_user_post(user_id: int, post_id: int):
    """Get a specific post by a specific user."""
    return {
        "user_id": user_id,
        "post_id": post_id,
        "content": f"This is post {post_id} by user {user_id}",
    }

# You can have as many path parameters as you need.
# Each one gets its own type validation.
#
# Test: http://127.0.0.1:8000/users/5/posts/10


# ---- Step 7: Query Parameters ----
# Query parameters are the ?key=value parts of a URL.
# In FastAPI, any function parameter that's NOT in the path
# is automatically treated as a query parameter.

@app.get("/search")
def search_items(query: str, limit: int = 10, skip: int = 0):
    """
    Search for items.
    - query: the search term (required)
    - limit: how many results to return (optional, default 10)
    - skip: how many results to skip (optional, default 0)
    """
    return {
        "query": query,
        "limit": limit,
        "skip": skip,
        "results": [f"Result {i} for '{query}'" for i in range(skip, skip + limit)],
    }

# "query: str"         -> Required (no default value)
# "limit: int = 10"    -> Optional with default of 10
# "skip: int = 0"      -> Optional with default of 0
#
# Test these URLs:
#   http://127.0.0.1:8000/search?query=python
#   http://127.0.0.1:8000/search?query=python&limit=5
#   http://127.0.0.1:8000/search?query=python&limit=5&skip=2
#   http://127.0.0.1:8000/search  (error! "query" is required)


# ---- Step 8: Mixing Path and Query Parameters ----
# You can combine both in a single endpoint.

@app.get("/categories/{category}/items")
def get_category_items(
    category: str,
    sort_by: str = "name",
    ascending: bool = True,
):
    """Get items in a category with sorting options."""
    return {
        "category": category,
        "sort_by": sort_by,
        "ascending": ascending,
        "items": [
            f"{category} item 1",
            f"{category} item 2",
            f"{category} item 3",
        ],
    }

# "category" is in the path -> path parameter
# "sort_by" and "ascending" are NOT in the path -> query parameters
#
# Test: http://127.0.0.1:8000/categories/electronics/items?sort_by=price&ascending=false
#
# Notice: FastAPI even converts "false" (string) to False (boolean)!


# ---- Step 9: Other HTTP Methods ----
# FastAPI has a decorator for every HTTP method:

@app.post("/items")
def create_item():
    """Create a new item (we'll do this properly in the next lesson)."""
    return {"message": "Item created!"}


@app.put("/items/{item_id}")
def update_item(item_id: int):
    """Update an item."""
    return {"message": f"Item {item_id} updated!"}


@app.delete("/items/{item_id}")
def delete_item(item_id: int):
    """Delete an item."""
    return {"message": f"Item {item_id} deleted!"}

# Flask:    @app.route("/items", methods=["POST"])
# FastAPI:  @app.post("/items")
#
# Much cleaner and more readable!


# ---- Run with Python (optional) ----
# This lets you run the file directly with: python 04_fastapi_basics.py
# But the recommended way is: uvicorn 04_fastapi_basics:app --reload

if __name__ == "__main__":
    import uvicorn
    print("Starting FastAPI with Uvicorn...")
    print("Docs available at: http://127.0.0.1:8000/docs")
    uvicorn.run("04_fastapi_basics:app", host="127.0.0.1", port=8000, reload=True)


# --- WHAT JUST HAPPENED? ---
#
# We built a FastAPI app with multiple endpoints that showcase
# FastAPI's main advantages over Flask:
#
# 1. CLEANER SYNTAX
#    Flask:    @app.route("/items", methods=["GET"])
#    FastAPI:  @app.get("/items")
#
# 2. AUTOMATIC TYPE VALIDATION
#    Flask:    You have to manually check and convert types
#    FastAPI:  Just add type hints (item_id: int) and it's handled
#
# 3. AUTOMATIC JSON CONVERSION
#    Flask:    return jsonify({"key": "value"})
#    FastAPI:  return {"key": "value"}
#
# 4. AUTOMATIC DOCUMENTATION
#    Flask:    You need to install and configure Swagger manually
#    FastAPI:  Just visit /docs -- it's built in!
#
# 5. BETTER ERROR MESSAGES
#    Flask:    500 Internal Server Error (unhelpful)
#    FastAPI:  {"detail": [{"msg": "value is not a valid integer"}]}
#
# --- FLASK vs FASTAPI COMPARISON ---
#
#   Feature           | Flask              | FastAPI
#   ------------------|--------------------|--------------------
#   Speed             | Good               | Excellent (async)
#   Auto docs         | No (need plugins)  | Yes (built-in)
#   Type validation   | Manual             | Automatic
#   Learning curve    | Very easy          | Easy
#   Maturity          | 2010, very mature   | 2018, rapidly growing
#   Community         | Huge               | Large and growing
#   JSON responses    | jsonify() needed   | Automatic
#   Async support     | Limited            | Full native support
#
# When to use Flask: Simple apps, learning, lots of tutorials available.
# When to use FastAPI: APIs, type safety, auto docs, performance.

# --- KEY TAKEAWAYS ---
# 1. FastAPI is a modern Python web framework with automatic docs and validation.
# 2. Run with: uvicorn filename:app --reload
# 3. @app.get(), @app.post(), @app.put(), @app.delete() for HTTP methods.
# 4. Type hints (param: int) give you free validation and documentation.
# 5. Parameters in the path are path parameters; others are query parameters.
# 6. Visit /docs for interactive API documentation -- no setup needed.
# 7. Return plain dicts -- FastAPI converts them to JSON automatically.

# --- TRY IT YOURSELF ---
# 1. Add a /greet/{name} endpoint that greets the user by name.
# 2. Add a /calculate endpoint with query params: a (int), b (int), operation (str).
# 3. Visit /docs and test every endpoint from the browser.
# 4. Try sending wrong types (e.g., a string where an int is expected) and
#    see the automatic error messages.
# 5. Add a /health endpoint that returns {"status": "healthy"}.
