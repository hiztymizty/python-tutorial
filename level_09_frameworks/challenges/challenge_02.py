# ============================================
# Level 9 - Challenge 2: Flask Hello World with 3 Routes
# ============================================
# Build a Flask app with at least 3 routes.
#
# Skills tested:
# - Creating a Flask app
# - Defining routes with @app.route()
# - Returning JSON responses
# - URL parameters
# ============================================

# INSTRUCTIONS:
# Complete the Flask app below with 3 routes:
#
# 1. GET /          -> Return {"message": "Welcome to my API!"}
# 2. GET /about     -> Return {"app": "My Flask App", "version": "1.0"}
# 3. GET /greet/<name> -> Return {"greeting": "Hello, <name>!"}
#    Example: /greet/Alice -> {"greeting": "Hello, Alice!"}
#
# BONUS routes (optional):
# 4. GET /add/<int:a>/<int:b> -> Return {"result": a + b}
# 5. GET /time       -> Return {"current_time": "<current time as string>"}
#
# To test:
#   1. Run: python challenge_02.py
#   2. Open http://127.0.0.1:5000 in your browser
#   3. Try each route!

# Install first: pip install flask

from flask import Flask, jsonify

app = Flask(__name__)


# ---- Route 1: Home Page ----
# YOUR CODE HERE
# @app.route("/")
# def home():
#     ...


# ---- Route 2: About Page ----
# YOUR CODE HERE


# ---- Route 3: Greeting with Name ----
# YOUR CODE HERE
# Hint: Use <name> in the route to capture a URL parameter


# ---- BONUS Route 4: Addition ----
# YOUR CODE HERE
# Hint: Use <int:a> and <int:b> in the route


# ---- BONUS Route 5: Current Time ----
# YOUR CODE HERE
# Hint: from datetime import datetime
#       datetime.now().strftime("%Y-%m-%d %H:%M:%S")


# ---- Run the app ----
if __name__ == "__main__":
    print("Flask Challenge App running!")
    print("Test these routes:")
    print("  http://127.0.0.1:5000/")
    print("  http://127.0.0.1:5000/about")
    print("  http://127.0.0.1:5000/greet/YourName")
    print("  http://127.0.0.1:5000/add/5/3")
    print("  http://127.0.0.1:5000/time")
    app.run(debug=True)
