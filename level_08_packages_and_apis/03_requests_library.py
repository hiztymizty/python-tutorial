# ============================================
# Level 8 - Lesson 3: The requests Library
# ============================================
# Real-life analogy: Think of the internet like a postal system.
# When you type a URL into your browser, you are sending a LETTER
# (a request) to a server. The server reads your letter, figures
# out what you want, and sends back a REPLY (a response). The
# reply might contain a web page, some data, or an error message.
#
# The `requests` library lets your Python programs send those
# letters and read the replies -- all with a few lines of code.
# No stamps required.
#
# What you'll learn:
# - How to install the requests library
# - Making GET requests (asking for data)
# - Understanding the Response object
# - Making POST requests (sending data)
# - Adding headers and query parameters
# - Practical example with a real API
# ============================================


# --- THE CODE ---

# ---- Step 0: Installing requests ----
# Before using requests, you need to install it.
# In your terminal (with your virtual environment active!):
#
#     pip install requests
#
# That's it! pip downloads it from PyPI and you're ready to go.

import requests


# ---- Step 1: Your First GET Request ----
# A GET request says "Hey server, give me some data."
# It's the most common type of request -- it's what your browser
# does every time you visit a web page.

print("=" * 55)
print("1. Making a GET Request")
print("=" * 55)

# JSONPlaceholder is a free fake API for testing.
# It returns dummy data that looks like a real API.
url = "https://jsonplaceholder.typicode.com/posts/1"

response = requests.get(url)

print(f"URL:         {url}")
print(f"Status code: {response.status_code}")
print(f"Type:        {type(response)}")
print()

# Line-by-line:
# url = "https://..."       -- The address we want to contact
# response = requests.get() -- Send a GET request, store the reply
# response.status_code      -- A number telling us if it worked
#   200 = "OK, here's your data"
#   404 = "Not found"
#   500 = "Server broke"


# ---- Step 2: The Response Object ----
# The response object is like an envelope. It contains:
# - A status code (was the delivery successful?)
# - Headers (extra info, like the postmark on an envelope)
# - A body (the actual content / data)

print("=" * 55)
print("2. Exploring the Response Object")
print("=" * 55)

# .status_code -- Did it work?
print(f"Status code: {response.status_code}")
print(f"OK?          {response.ok}")          # True if 200-299
print()

# .text -- The raw response body as a string
print("--- .text (raw text, first 200 chars) ---")
print(response.text[:200])
print()

# .json() -- Parse the response as JSON (returns a Python dict!)
data = response.json()
print("--- .json() (parsed into Python dict) ---")
print(f"Type:    {type(data)}")
print(f"Title:   {data['title']}")
print(f"User ID: {data['userId']}")
print(f"Body:    {data['body'][:60]}...")
print()

# .headers -- Metadata about the response
print("--- .headers (selected) ---")
print(f"Content-Type:   {response.headers.get('Content-Type')}")
print(f"Content-Length: {response.headers.get('Content-Length')}")
print()


# ---- Step 3: GET Request with Query Parameters ----
# Query parameters are the ?key=value pairs in a URL.
# Example: https://api.example.com/search?q=python&limit=5
#
# You COULD glue them into the URL string manually, but
# requests has a cleaner way: the `params` argument.

print("=" * 55)
print("3. GET with Query Parameters")
print("=" * 55)

url = "https://jsonplaceholder.typicode.com/posts"
params = {
    "userId": 1,       # Only get posts by user 1
    "_limit": 3,       # Only get 3 results
}

response = requests.get(url, params=params)
posts = response.json()

print(f"Requested URL: {response.url}")   # See the full URL with params
print(f"Got {len(posts)} posts:")
for post in posts:
    print(f"  [{post['id']}] {post['title'][:50]}...")
print()

# Line-by-line:
# params = {"userId": 1, "_limit": 3}
#   -- A dictionary of key-value pairs to add to the URL
# requests.get(url, params=params)
#   -- requests builds the URL for you: .../posts?userId=1&_limit=3
# response.url
#   -- Shows the actual URL that was sent (with params attached)


# ---- Step 4: Making a POST Request ----
# A POST request says "Hey server, here's some data for you."
# It's used to CREATE new things: new users, new posts, new orders.
#
# Analogy: GET = "Can I see the menu?"
#          POST = "I'd like to place an order."

print("=" * 55)
print("4. Making a POST Request")
print("=" * 55)

url = "https://jsonplaceholder.typicode.com/posts"

# The data we want to send (a new blog post):
new_post = {
    "title": "My First API Post",
    "body": "This post was created by Python!",
    "userId": 1,
}

# Send it with requests.post()
response = requests.post(url, json=new_post)

print(f"Status code: {response.status_code}")   # 201 = "Created"
print(f"Response:")
created = response.json()
for key, value in created.items():
    print(f"  {key}: {value}")
print()

# Line-by-line:
# new_post = {...}
#   -- A Python dictionary with the data to send
# requests.post(url, json=new_post)
#   -- Send a POST request. The `json=` argument automatically:
#      1. Converts the dict to a JSON string
#      2. Sets the Content-Type header to "application/json"
# response.status_code == 201
#   -- 201 means "Created" -- the server accepted our data

# Note: JSONPlaceholder is a FAKE API. It pretends to create the
# post and gives you back an ID, but nothing is actually saved.


# ---- Step 5: Custom Headers ----
# Headers are extra info you send with your request.
# They're like writing "FRAGILE" or "URGENT" on an envelope.
# Common uses: authentication tokens, content types, API versions.

print("=" * 55)
print("5. Custom Headers")
print("=" * 55)

url = "https://jsonplaceholder.typicode.com/posts/1"

headers = {
    "Accept": "application/json",       # "I want JSON back"
    "User-Agent": "PythonLearner/1.0",  # "Here's who I am"
    "X-Custom-Header": "HelloWorld",    # Custom header (for fun)
}

response = requests.get(url, headers=headers)

print(f"Status: {response.status_code}")
print(f"Our custom header was sent along with the request.")
print(f"The server may or may not use it -- but we sent it!")
print()

# In real APIs, you'll often need to send:
# "Authorization": "Bearer YOUR_TOKEN_HERE"
# "API-Key": "your-secret-key"
# We'll cover this more in Lesson 5.


# ---- Step 6: Handling Errors Gracefully ----
# Not every request succeeds. The server might be down, the
# URL might be wrong, or your internet might be off.
# Always handle errors!

print("=" * 55)
print("6. Handling Errors")
print("=" * 55)

# Method 1: Check the status code manually
url_bad = "https://jsonplaceholder.typicode.com/posts/99999"
response = requests.get(url_bad)

if response.status_code == 200:
    print("Success! Got the data.")
elif response.status_code == 404:
    print("404 -- Not found! That resource doesn't exist.")
else:
    print(f"Unexpected status: {response.status_code}")
print()

# Method 2: Use raise_for_status() to throw an exception
print("Using raise_for_status():")
try:
    response = requests.get("https://httpstat.us/500")  # Forces a 500 error
    response.raise_for_status()                          # Raises an exception!
except requests.exceptions.HTTPError as e:
    print(f"  HTTP Error: {e}")
except requests.exceptions.ConnectionError:
    print("  Connection Error: Could not reach the server.")
except requests.exceptions.Timeout:
    print("  Timeout: The server took too long to respond.")
except requests.exceptions.RequestException as e:
    print(f"  Request failed: {e}")
print()


# ---- Step 7: Timeouts ----
# Always set a timeout! Without one, your program could hang
# forever if the server never responds.

print("=" * 55)
print("7. Timeouts")
print("=" * 55)

try:
    # Wait at most 5 seconds for a response
    response = requests.get(
        "https://jsonplaceholder.typicode.com/posts/1",
        timeout=5
    )
    print(f"Got response in time! Status: {response.status_code}")
except requests.exceptions.Timeout:
    print("The request timed out after 5 seconds!")
print()


# ---- Step 8: Practical Example ----
# Let's put it all together: fetch multiple posts, display them
# nicely, and handle errors.

print("=" * 55)
print("8. Practical Example: Blog Post Viewer")
print("=" * 55)

def fetch_user_posts(user_id, limit=3):
    """Fetch blog posts for a specific user from JSONPlaceholder."""
    url = "https://jsonplaceholder.typicode.com/posts"
    params = {"userId": user_id, "_limit": limit}

    try:
        response = requests.get(url, params=params, timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching posts: {e}")
        return []

# Fetch posts for user 1
posts = fetch_user_posts(user_id=1, limit=3)

if posts:
    print(f"Found {len(posts)} posts:")
    print("-" * 40)
    for post in posts:
        print(f"Post #{post['id']}")
        print(f"  Title: {post['title']}")
        print(f"  Body:  {post['body'][:80]}...")
        print()
else:
    print("No posts found or an error occurred.")


# --- WHAT JUST HAPPENED? ---
# 1. We imported the `requests` library (installed via pip).
# 2. We used `requests.get(url)` to fetch data from a server.
# 3. The response object gave us:
#    - .status_code  (200 = OK, 404 = Not Found, etc.)
#    - .text         (raw text of the response body)
#    - .json()       (parsed JSON as a Python dictionary)
#    - .headers      (metadata about the response)
#    - .url          (the actual URL that was requested)
#    - .ok           (True if status code is 200-299)
# 4. We used `requests.post(url, json=data)` to send data.
# 5. We added query parameters with `params={}`.
# 6. We added custom headers with `headers={}`.
# 7. We handled errors with try/except and raise_for_status().
# 8. We always set a timeout to avoid hanging forever.
#
# Postal analogy recap:
#   GET  = "Please send me the information at this address"
#   POST = "Here's a package I'm delivering to this address"
#   Response = The reply letter you get back
#   Status code = The delivery confirmation ("Delivered" or "Address not found")
#   Headers = Notes written on the envelope
#   Timeout = "If I don't hear back in 5 minutes, forget it"


# --- KEY TAKEAWAYS ---
# 1. Install requests:          pip install requests
# 2. GET request:               requests.get(url)
# 3. POST request:              requests.post(url, json=data)
# 4. Check status:              response.status_code or response.ok
# 5. Get JSON data:             response.json()
# 6. Add query params:          requests.get(url, params={...})
# 7. Add headers:               requests.get(url, headers={...})
# 8. Handle errors:             try/except + raise_for_status()
# 9. ALWAYS set a timeout:      requests.get(url, timeout=10)


# --- TRY IT YOURSELF ---
# 1. Fetch a single post (id=5) and print its title and body.
# 2. Fetch all comments for post 1:
#    URL: https://jsonplaceholder.typicode.com/posts/1/comments
# 3. Create a new post using requests.post() and print the response.
# 4. Try requesting a URL that doesn't exist and handle the 404.
# 5. Fetch posts for users 1-5 and count how many each user has.
