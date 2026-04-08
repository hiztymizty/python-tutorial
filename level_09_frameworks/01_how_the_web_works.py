# ============================================
# Level 9 - Lesson 1: How the Web Works
# ============================================
# Real-life analogy: The internet works like a restaurant.
# You (the CLIENT) sit at a table and order food.
# Your order goes to the kitchen (the SERVER).
# The kitchen prepares your food and sends it back.
# The WAITER carrying your order back and forth? That's HTTP.
#
# Every time you open a website, your browser (client) sends a
# REQUEST to a server, and the server sends back a RESPONSE.
# That's it. That's the entire web in two sentences.
#
# What you'll learn:
# - The client-server model
# - What HTTP is and how it works
# - Request methods: GET, POST, PUT, DELETE
# - Response status codes: 200, 404, 500, etc.
# - URL structure: protocol, domain, path, query params
# - How to see all of this in Python with the requests library
# ============================================

import requests


# --- THE CODE ---

# ---- The Client-Server Model ----
# CLIENT = the thing making the request (your browser, your Python script)
# SERVER = the thing responding (a computer somewhere running code)
#
# You've already used this! In Level 8, when you called an API,
# your Python script was the CLIENT and the API was the SERVER.

print("=" * 60)
print("LESSON 1: HOW THE WEB WORKS")
print("=" * 60)


# ---- HTTP: The Language of the Web ----
# HTTP stands for HyperText Transfer Protocol.
# It's a set of rules for how clients and servers communicate.
#
# Think of it like the language you use at a restaurant:
#   "I'd like the burger, please." (REQUEST)
#   "Here's your burger. Enjoy!" (RESPONSE)
#
# Every HTTP conversation has two parts:
#   1. REQUEST  -- what the client sends
#   2. RESPONSE -- what the server sends back


# ---- URL Structure ----
# Let's break down a URL (Uniform Resource Locator):
#
#   https://api.example.com/users/42?format=json&lang=en
#   |_____|  |_____________| |______|  |________________|
#   protocol    domain        path      query parameters
#
#   protocol: https:// -- the rules for communication (secure HTTP)
#   domain:   api.example.com -- which server to talk to
#   path:     /users/42 -- which specific resource you want
#   query:    ?format=json&lang=en -- extra options/filters

print()
print("--- URL STRUCTURE ---")
print()

example_url = "https://httpbin.org/get?name=Alice&age=30"
print(f"Full URL: {example_url}")
print()
print("Broken down:")
print("  Protocol: https://")
print("  Domain:   httpbin.org")
print("  Path:     /get")
print("  Query:    ?name=Alice&age=30")
print("    - name = Alice")
print("    - age = 30")


# ---- HTTP Methods (Verbs) ----
# Each request has a METHOD that says what you want to do:
#
#   METHOD   | Purpose           | Restaurant analogy
#   ---------|-------------------|-----------------------------
#   GET      | Read/retrieve     | "Can I see the menu?"
#   POST     | Create new        | "I'd like to place an order."
#   PUT      | Update/replace    | "Change my order to the fish."
#   DELETE   | Remove            | "Cancel my order, please."
#   PATCH    | Partial update    | "Add extra cheese to my order."
#
# GET is the most common. Every time you open a website, your
# browser sends a GET request.

print()
print("--- HTTP METHODS ---")
print()
print("GET    = Read data      (viewing a webpage)")
print("POST   = Create data    (submitting a form)")
print("PUT    = Replace data   (updating your profile)")
print("DELETE = Remove data    (deleting a post)")
print("PATCH  = Partial update (changing just your email)")


# ---- Making a Real Request ----
# Let's use the requests library to make a GET request and
# examine every part of the response.

print()
print("--- MAKING A REAL HTTP REQUEST ---")
print()

# httpbin.org is a free service that echoes back your requests
# Perfect for learning how HTTP works!
response = requests.get("https://httpbin.org/get", params={"name": "Alice", "level": "9"})

print(f"Request Method:  GET")
print(f"Request URL:     {response.url}")
print(f"Status Code:     {response.status_code}")
print(f"Content Type:    {response.headers.get('Content-Type')}")
print()

# The response body (what the server sent back)
data = response.json()
print("Response body (JSON):")
print(f"  Your args: {data.get('args', {})}")
print(f"  Your URL:  {data.get('url', 'N/A')}")


# ---- Status Codes ----
# Every response includes a STATUS CODE -- a number that tells
# you what happened. Think of it like a report card for your request.
#
#   Code | Meaning                | Analogy
#   -----|------------------------|--------------------------------
#   200  | OK -- success!         | "Here's your food. Enjoy!"
#   201  | Created                | "Your reservation is confirmed."
#   301  | Moved permanently      | "We moved to a new location."
#   400  | Bad request            | "I can't read your order."
#   401  | Unauthorized           | "You need a membership card."
#   403  | Forbidden              | "Members only. You can't come in."
#   404  | Not found              | "We don't serve that dish."
#   500  | Internal server error  | "The kitchen is on fire!"

print()
print("--- COMMON STATUS CODES ---")
print()

status_codes = {
    200: "OK -- Success!",
    201: "Created -- New resource made",
    301: "Moved Permanently -- Go to the new URL",
    400: "Bad Request -- Your request doesn't make sense",
    401: "Unauthorized -- You need to log in",
    403: "Forbidden -- You don't have permission",
    404: "Not Found -- That resource doesn't exist",
    500: "Internal Server Error -- Something broke on the server",
}

for code, meaning in status_codes.items():
    print(f"  {code}: {meaning}")


# ---- Let's See Different Status Codes in Action ----
print()
print("--- STATUS CODES IN ACTION ---")
print()

# 200 OK
r200 = requests.get("https://httpbin.org/status/200")
print(f"GET /status/200  -> {r200.status_code} (Success!)")

# 404 Not Found
r404 = requests.get("https://httpbin.org/status/404")
print(f"GET /status/404  -> {r404.status_code} (Not Found!)")

# 500 Internal Server Error
r500 = requests.get("https://httpbin.org/status/500")
print(f"GET /status/500  -> {r500.status_code} (Server Error!)")


# ---- Request Headers ----
# Headers are extra information attached to requests and responses.
# Think of them like the fine print on a restaurant order:
#   "I'm allergic to nuts" (Accept: application/json)
#   "I speak English" (Accept-Language: en)

print()
print("--- REQUEST HEADERS ---")
print()

response = requests.get(
    "https://httpbin.org/headers",
    headers={"X-My-Custom-Header": "Hello from Python!"}
)
headers_data = response.json()
print("Headers the server saw:")
for key, value in headers_data.get("headers", {}).items():
    print(f"  {key}: {value}")


# ---- POST Request with a Body ----
# GET requests ask for data. POST requests SEND data.
# When you fill out a form and click "Submit", that's a POST.

print()
print("--- POST REQUEST WITH DATA ---")
print()

post_response = requests.post(
    "https://httpbin.org/post",
    json={"username": "alice", "message": "Hello, server!"}
)
post_data = post_response.json()
print(f"Status: {post_response.status_code}")
print(f"Data we sent: {post_data.get('json', {})}")
print(f"The server received it and echoed it back!")


# ---- Checking if a Request Succeeded ----
# You can use response.ok or check the status code directly

print()
print("--- CHECKING SUCCESS ---")
print()

good = requests.get("https://httpbin.org/get")
bad = requests.get("https://httpbin.org/status/404")

print(f"Good request: status={good.status_code}, ok={good.ok}")
print(f"Bad request:  status={bad.status_code}, ok={bad.ok}")

# Pro tip: raise_for_status() raises an exception on bad status codes
try:
    bad.raise_for_status()
except requests.exceptions.HTTPError as e:
    print(f"Error caught: {e}")


# --- WHAT JUST HAPPENED? ---
#
# 1. We learned the CLIENT-SERVER model.
#    Client sends a REQUEST, server sends back a RESPONSE.
#    Your browser is a client. Your Python script is a client.
#
# 2. We learned about HTTP METHODS.
#    GET = read, POST = create, PUT = update, DELETE = remove.
#
# 3. We broke down URL STRUCTURE.
#    Protocol + domain + path + query parameters.
#
# 4. We explored STATUS CODES.
#    200 = OK, 404 = not found, 500 = server error, etc.
#
# 5. We sent HEADERS and POST data.
#    Headers add metadata. POST bodies send data to the server.
#
# 6. We used the `requests` library to see all of this in real Python.


# --- KEY TAKEAWAYS ---
#
# 1. The web is just clients sending requests and servers sending
#    responses. That's it. Everything else is details.
#
# 2. HTTP methods tell the server WHAT you want to do.
#    GET reads. POST creates. PUT updates. DELETE removes.
#
# 3. Status codes tell YOU what happened.
#    2xx = success. 3xx = redirect. 4xx = your mistake. 5xx = server's mistake.
#
# 4. URLs have structure: protocol://domain/path?query=params
#
# 5. Headers carry extra information about requests and responses.
#
# 6. The `requests` library makes all of this easy in Python.


# --- TRY IT YOURSELF ---
#
# 1. Make a GET request to "https://httpbin.org/ip" and print your
#    IP address from the response.
#
# 2. Make a POST request to "https://httpbin.org/post" with your
#    name and favorite programming language as JSON data.
#    Print the echoed response.
#
# 3. Try requesting "https://httpbin.org/status/418" -- what
#    status code do you get? Look up what it means!
#
# 4. Make a GET request with a custom header called "X-Student-Name"
#    set to your name. Send it to "https://httpbin.org/headers"
#    and verify the server received it.
