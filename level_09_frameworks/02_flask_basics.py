# ============================================
# Level 9 - Lesson 2: Flask Basics
# ============================================
# Real-life analogy: Flask is like a food truck.
# A full restaurant (Django) has everything: tables, waiters,
# a huge menu, and a booking system. But sometimes you just
# need a small truck that serves great tacos.
#
# Flask is that food truck. It's lightweight, simple, and gives
# you exactly what you need to serve web pages and APIs --
# nothing more, nothing less. You add what you want.
#
# What you'll learn:
# - What Flask is and why it's popular
# - Creating a "Hello World" Flask app
# - Routes with @app.route()
# - URL parameters and query strings
# - Handling GET and POST requests
# - Returning JSON with jsonify()
# - Brief intro to templates
# ============================================

# NOTE: This file is a Flask application. To run it:
#   1. Install Flask:  pip install flask
#   2. Run this file:  python 02_flask_basics.py
#   3. Open your browser to: http://127.0.0.1:5000
#   4. Press Ctrl+C in the terminal to stop the server.

from flask import Flask, jsonify, request


# --- THE CODE ---

# ---- Step 1: Create the Flask App ----
# This creates your web application. Think of it as
# opening your food truck for business.

app = Flask(__name__)

# __name__ tells Flask where your app lives. Don't overthink it.
# Just always pass __name__ for now.


# ---- Step 2: Your First Route ----
# A ROUTE is a URL path that your app responds to.
# The @app.route() decorator connects a URL to a Python function.
#
# Analogy: A route is like a menu item.
#   /         -> "Welcome!" (the front door)
#   /menu     -> list of dishes
#   /order    -> place an order

@app.route("/")
def home():
    """The home page -- the front door of your app."""
    return "Hello, World! Welcome to my first Flask app!"


@app.route("/about")
def about():
    """An about page."""
    return "This is a Flask app built in Level 9 of our Python course!"


# ---- Step 3: URL Parameters ----
# You can put variables right in the URL!
# Flask captures them and passes them to your function.
#
# Analogy: Ordering at a restaurant by saying
# "I'd like the burger for TABLE 5" -- the table number is a parameter.

@app.route("/hello/<name>")
def hello_name(name):
    """Greet a specific person. Try: /hello/Alice"""
    return f"Hello, {name}! Nice to meet you!"


# You can also specify the type of the parameter
@app.route("/square/<int:number>")
def square(number):
    """Square a number. Try: /square/7"""
    result = number ** 2
    return f"The square of {number} is {result}"


# ---- Step 4: Query Parameters ----
# Query parameters are the ?key=value part of a URL.
# Use request.args to access them.
#
# Example: /search?q=python&limit=5
#   request.args.get("q")     -> "python"
#   request.args.get("limit") -> "5"

@app.route("/search")
def search():
    """
    Search with query params.
    Try: /search?q=python&limit=5
    """
    query = request.args.get("q", "nothing")        # default = "nothing"
    limit = request.args.get("limit", 10, type=int)  # default = 10, convert to int
    return f"Searching for '{query}' with limit {limit}"


# ---- Step 5: Returning JSON ----
# APIs usually return JSON, not plain text.
# Use jsonify() to convert Python dicts to JSON responses.

@app.route("/api/info")
def api_info():
    """Return JSON data. Try: /api/info"""
    return jsonify({
        "app_name": "My Flask App",
        "version": "1.0",
        "level": 9,
        "framework": "Flask"
    })


@app.route("/api/fruits")
def api_fruits():
    """Return a list of fruits as JSON."""
    fruits = [
        {"name": "Apple", "color": "red", "price": 1.50},
        {"name": "Banana", "color": "yellow", "price": 0.75},
        {"name": "Cherry", "color": "red", "price": 3.00},
    ]
    return jsonify(fruits)


# ---- Step 6: Handling POST Requests ----
# By default, routes only accept GET requests.
# To accept POST (for receiving data), specify methods=["POST"].

@app.route("/api/echo", methods=["POST"])
def echo():
    """
    Receives JSON data and echoes it back.
    Test with:
      curl -X POST http://127.0.0.1:5000/api/echo \
           -H "Content-Type: application/json" \
           -d '{"message": "Hello!"}'
    """
    data = request.get_json()  # Parse the JSON body
    if data is None:
        return jsonify({"error": "No JSON data received"}), 400

    return jsonify({
        "you_sent": data,
        "status": "received!"
    })


# ---- Step 7: A Route That Handles Both GET and POST ----

@app.route("/api/greet", methods=["GET", "POST"])
def greet():
    """
    GET:  /api/greet?name=Alice  -> returns a greeting
    POST: send {"name": "Alice"} -> returns a greeting
    """
    if request.method == "GET":
        name = request.args.get("name", "stranger")
    else:  # POST
        data = request.get_json() or {}
        name = data.get("name", "stranger")

    return jsonify({"greeting": f"Hello, {name}!", "method": request.method})


# ---- Step 8: Error Handling ----
# You can return custom error responses with status codes.

@app.route("/api/divide/<int:a>/<int:b>")
def divide(a, b):
    """
    Divide two numbers. Try: /api/divide/10/3
    Also try: /api/divide/10/0
    """
    if b == 0:
        return jsonify({"error": "Cannot divide by zero!"}), 400

    result = a / b
    return jsonify({"result": result, "operation": f"{a} / {b}"})


# ---- Step 9: Custom 404 Page ----

@app.errorhandler(404)
def not_found(error):
    """Custom response when someone visits a URL that doesn't exist."""
    return jsonify({
        "error": "Not found",
        "message": "This page doesn't exist. Check the URL and try again."
    }), 404


# ---- Running the Server ----
# This starts the Flask development server.
# debug=True means it will:
#   1. Auto-reload when you change code
#   2. Show detailed error messages

if __name__ == "__main__":
    print()
    print("=" * 50)
    print("  FLASK APP IS STARTING!")
    print("  Open http://127.0.0.1:5000 in your browser")
    print()
    print("  Try these URLs:")
    print("    http://127.0.0.1:5000/")
    print("    http://127.0.0.1:5000/about")
    print("    http://127.0.0.1:5000/hello/Alice")
    print("    http://127.0.0.1:5000/square/7")
    print("    http://127.0.0.1:5000/search?q=python&limit=5")
    print("    http://127.0.0.1:5000/api/info")
    print("    http://127.0.0.1:5000/api/fruits")
    print("    http://127.0.0.1:5000/api/divide/10/3")
    print()
    print("  Press Ctrl+C to stop the server")
    print("=" * 50)
    print()

    app.run(debug=True)


# --- WHAT JUST HAPPENED? ---
#
# 1. We created a Flask app with Flask(__name__).
#
# 2. We defined ROUTES using @app.route("/path").
#    Each route connects a URL to a Python function.
#
# 3. We used URL PARAMETERS like /hello/<name> to capture
#    values from the URL and pass them to our function.
#
# 4. We used QUERY PARAMETERS with request.args.get()
#    to read ?key=value from the URL.
#
# 5. We returned JSON with jsonify() -- the standard format
#    for web APIs.
#
# 6. We handled POST requests to receive data from clients.
#
# 7. We added error handling with custom status codes.


# --- KEY TAKEAWAYS ---
#
# 1. Flask is a lightweight web framework. It's perfect for
#    learning and for small-to-medium projects.
#
# 2. A route = a URL + a function. The decorator @app.route()
#    connects them.
#
# 3. URL parameters go in the path: /users/<user_id>
#    Query parameters go after ?: /search?q=python
#
# 4. Use jsonify() to return JSON from your API endpoints.
#
# 5. Use request.get_json() to read JSON data from POST requests.
#
# 6. Return a tuple (response, status_code) to set custom status codes.
#
# 7. app.run(debug=True) starts the development server.
#    NEVER use debug=True in production!


# --- TRY IT YOURSELF ---
#
# 1. Add a route /api/multiply/<int:a>/<int:b> that returns
#    the product of two numbers as JSON.
#
# 2. Add a route /api/reverse/<text> that returns the text
#    reversed. Example: /api/reverse/hello -> "olleh"
#
# 3. Add a route /api/bmi that accepts POST with JSON data
#    {"weight_kg": 70, "height_m": 1.75} and returns the BMI.
#    Formula: BMI = weight / (height ** 2)
#
# 4. What happens if you visit /hello without a name?
#    Can you add a default route for /hello that says
#    "Hello, stranger!"?
