# ============================================
# Level 9 - Challenge 1: HTTP Requests Explorer
# ============================================
# Make HTTP requests and examine responses.
#
# Skills tested:
# - Using the requests library
# - Understanding HTTP methods and status codes
# - Reading JSON responses
# - Working with headers
# ============================================

# INSTRUCTIONS:
# Complete each task below. Each function should return the
# expected value. Test your solutions by running this file.
#
# Install first: pip install requests

import requests


# ---- Task 1: Simple GET Request ----
# Make a GET request to https://httpbin.org/get
# Return the status code (should be 200).

def task_1_simple_get():
    """Make a GET request and return the status code."""
    # YOUR CODE HERE
    # Hint: response = requests.get(url)
    # Hint: return response.status_code
    pass


# ---- Task 2: Read JSON Response ----
# Make a GET request to https://httpbin.org/json
# Return the JSON response as a Python dictionary.

def task_2_read_json():
    """Make a GET request and return the JSON body."""
    # YOUR CODE HERE
    # Hint: response.json() converts JSON to a Python dict
    pass


# ---- Task 3: Query Parameters ----
# Make a GET request to https://httpbin.org/get with
# query parameters: name="Python" and level=9
# Return the "args" dictionary from the response JSON.
# Expected: {"level": "9", "name": "Python"}

def task_3_query_params():
    """Send query parameters and return the 'args' from response."""
    # YOUR CODE HERE
    # Hint: requests.get(url, params={"key": "value"})
    pass


# ---- Task 4: POST with JSON Body ----
# Make a POST request to https://httpbin.org/post
# Send this JSON body: {"message": "Hello from Python!"}
# Return the "json" field from the response.

def task_4_post_json():
    """Send a POST request with JSON body."""
    # YOUR CODE HERE
    # Hint: requests.post(url, json={"key": "value"})
    pass


# ---- Task 5: Custom Headers ----
# Make a GET request to https://httpbin.org/headers with
# a custom header: "X-My-Header": "Python-Learner"
# Return the "headers" dictionary from the response JSON.

def task_5_custom_headers():
    """Send a request with custom headers."""
    # YOUR CODE HERE
    # Hint: requests.get(url, headers={"Header-Name": "value"})
    pass


# ---- Task 6: Handle Different Status Codes ----
# Make a GET request to https://httpbin.org/status/404
# Return a tuple of (status_code, is_success).
# is_success should be True if status code is 200-299, False otherwise.

def task_6_status_codes():
    """Check status codes and determine if the request was successful."""
    # YOUR CODE HERE
    # Hint: response.ok returns True for 200-299 status codes
    pass


# ---- Task 7: Multiple Requests ----
# Make GET requests to these URLs and return a dictionary
# mapping each URL to its status code:
#   https://httpbin.org/status/200
#   https://httpbin.org/status/201
#   https://httpbin.org/status/404
#   https://httpbin.org/status/500

def task_7_multiple_requests():
    """Make multiple requests and collect status codes."""
    urls = [
        "https://httpbin.org/status/200",
        "https://httpbin.org/status/201",
        "https://httpbin.org/status/404",
        "https://httpbin.org/status/500",
    ]
    # YOUR CODE HERE
    # Hint: Loop through URLs, make requests, build a dictionary
    pass


# ---- Test Runner ----
if __name__ == "__main__":
    print("=" * 50)
    print("CHALLENGE 1: HTTP Requests Explorer")
    print("=" * 50)

    tasks = [
        ("Task 1: Simple GET", task_1_simple_get, lambda r: r == 200),
        ("Task 2: Read JSON", task_2_read_json, lambda r: isinstance(r, dict)),
        ("Task 3: Query Params", task_3_query_params,
         lambda r: r == {"level": "9", "name": "Python"}),
        ("Task 4: POST JSON", task_4_post_json,
         lambda r: r == {"message": "Hello from Python!"}),
        ("Task 5: Custom Headers", task_5_custom_headers,
         lambda r: isinstance(r, dict) and "X-My-Header" in r),
        ("Task 6: Status Codes", task_6_status_codes,
         lambda r: r == (404, False)),
        ("Task 7: Multiple Requests", task_7_multiple_requests,
         lambda r: isinstance(r, dict) and len(r) == 4),
    ]

    passed = 0
    for name, func, check in tasks:
        try:
            result = func()
            if result is None:
                print(f"  [ ] {name} -- Not implemented yet")
            elif check(result):
                print(f"  [x] {name} -- PASSED")
                passed += 1
            else:
                print(f"  [ ] {name} -- FAILED (got: {result})")
        except Exception as e:
            print(f"  [ ] {name} -- ERROR: {e}")

    print(f"\nScore: {passed}/{len(tasks)}")
