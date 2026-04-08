# ============================================
# Level 8 - Lesson 5: Working with APIs
# ============================================
# Real-life analogy: Imagine going to a restaurant. You (the client)
# don't walk into the kitchen and cook your own food. Instead, you
# talk to a WAITER (the API). You tell the waiter what you want
# (a request), the waiter goes to the kitchen (the server), and
# comes back with your food (a response). The MENU is like the
# API documentation -- it tells you what you can order.
#
# An API (Application Programming Interface) works the same way.
# Your program talks to a server through a set of defined
# "endpoints" (menu items), and the server sends back data.
#
# What you'll learn:
# - What an API is and why they exist
# - REST API concepts: endpoints, HTTP methods
# - Status codes and what they mean
# - Authentication: API keys and Bearer tokens
# - Building a practical API client
# ============================================


# --- THE CODE ---

import requests
import json


# ---- Step 1: What is an API? ----
print("=" * 55)
print("1. What is an API?")
print("=" * 55)
print("""
API = Application Programming Interface

It's a CONTRACT between two programs:
  "If you send me a request in THIS format,
   I'll send you back data in THIS format."

Real-world API examples:
  - Weather apps use a weather API to get forecasts
  - Google Maps uses a maps API to show directions
  - Your bank app uses a banking API to show your balance
  - Spotify uses an API to serve you music data

You've already used an API in Lesson 3 (JSONPlaceholder)!
Now let's understand the deeper concepts.
""")


# ---- Step 2: REST API Concepts ----
print("=" * 55)
print("2. REST API Concepts")
print("=" * 55)
print("""
REST = Representational State Transfer
(Don't worry about the fancy name -- just know the concepts.)

Key ideas:
  1. ENDPOINTS -- specific URLs for specific data
     /users         --> all users
     /users/1       --> user with id 1
     /users/1/posts --> posts by user 1

  2. HTTP METHODS -- what you want to do
     GET    = Read data        ("Show me the menu")
     POST   = Create data      ("I'd like to order this")
     PUT    = Update data      ("Change my order to this")
     PATCH  = Partial update   ("Add extra cheese to my order")
     DELETE = Delete data      ("Cancel my order")

  3. REQUEST/RESPONSE -- the conversation
     You send a request --> Server processes it --> You get a response
""")


# ---- Step 3: HTTP Methods in Action ----
print("=" * 55)
print("3. HTTP Methods in Action (CRUD Operations)")
print("=" * 55)

base_url = "https://jsonplaceholder.typicode.com"

# --- CREATE (POST) ---
print("\n--- CREATE (POST) ---")
new_post = {
    "title": "Learning APIs",
    "body": "APIs are like restaurant waiters!",
    "userId": 1,
}
response = requests.post(f"{base_url}/posts", json=new_post, timeout=10)
print(f"Status: {response.status_code} (201 = Created)")
created = response.json()
print(f"Created post with id: {created.get('id')}")

# --- READ (GET) ---
print("\n--- READ (GET) ---")
response = requests.get(f"{base_url}/posts/1", timeout=10)
print(f"Status: {response.status_code} (200 = OK)")
post = response.json()
print(f"Title: {post['title'][:50]}...")

# --- UPDATE (PUT) ---
print("\n--- UPDATE (PUT) ---")
updated_post = {
    "id": 1,
    "title": "Updated Title",
    "body": "This post has been updated!",
    "userId": 1,
}
response = requests.put(f"{base_url}/posts/1", json=updated_post, timeout=10)
print(f"Status: {response.status_code} (200 = OK)")
print(f"New title: {response.json()['title']}")

# --- PARTIAL UPDATE (PATCH) ---
print("\n--- PARTIAL UPDATE (PATCH) ---")
partial_update = {"title": "Only changing the title"}
response = requests.patch(f"{base_url}/posts/1", json=partial_update, timeout=10)
print(f"Status: {response.status_code} (200 = OK)")
print(f"Patched title: {response.json()['title']}")

# --- DELETE (DELETE) ---
print("\n--- DELETE ---")
response = requests.delete(f"{base_url}/posts/1", timeout=10)
print(f"Status: {response.status_code} (200 = OK, resource deleted)")
print()


# ---- Step 4: Status Codes ----
print("=" * 55)
print("4. HTTP Status Codes")
print("=" * 55)
print("""
Status codes are 3-digit numbers that tell you what happened.
Think of them like delivery tracking updates:

  2xx -- SUCCESS (Your order was delivered!)
    200 OK              -- "Here's your data"
    201 Created         -- "Your new item was created"
    204 No Content      -- "Done, but nothing to show you"

  3xx -- REDIRECT (Your package was forwarded)
    301 Moved Permanently -- "This address changed, go here instead"
    304 Not Modified      -- "Nothing changed since you last asked"

  4xx -- CLIENT ERROR (You made a mistake on the form)
    400 Bad Request     -- "I can't understand your request"
    401 Unauthorized    -- "You need to log in first"
    403 Forbidden       -- "You're logged in, but not allowed"
    404 Not Found       -- "That doesn't exist"
    429 Too Many Reqs   -- "Slow down! You're asking too fast"

  5xx -- SERVER ERROR (The kitchen is on fire)
    500 Internal Error  -- "Something broke on our end"
    502 Bad Gateway     -- "Our server got a bad response"
    503 Service Down    -- "We're temporarily offline"
""")

# Let's demonstrate some status codes:
print("--- Demonstrating status codes ---")

endpoints = [
    ("200 OK", f"{base_url}/posts/1"),
    ("404 Not Found", f"{base_url}/posts/99999"),
]

for label, url in endpoints:
    response = requests.get(url, timeout=10)
    emoji_status = "OK" if response.ok else "FAIL"
    print(f"  [{emoji_status}] {label}: Got {response.status_code} from {url}")
print()


# ---- Step 5: Authentication ----
print("=" * 55)
print("5. API Authentication")
print("=" * 55)
print("""
Most real APIs require authentication. It's like showing your
ID to get into a building. There are several methods:

  1. API Key -- A secret code passed in the URL or headers
     Usually looks like: "api_key=abc123def456"

  2. Bearer Token -- A token passed in the Authorization header
     Usually looks like: "Authorization: Bearer eyJhbGciOi..."

  3. Basic Auth -- Username and password (encoded)
     Usually looks like: "Authorization: Basic dXNlcjpwYXNz"

  4. OAuth -- Complex but secure (used by Google, GitHub, etc.)
     Involves redirects and token exchanges.
""")

# Example 1: API Key in query parameters
print("--- API Key in query parameters ---")
# (This is a fake example -- the key won't work on JSONPlaceholder)
url = f"{base_url}/posts"
params = {
    "api_key": "your-secret-key-here",   # Some APIs want the key here
    "_limit": 2,
}
response = requests.get(url, params=params, timeout=10)
print(f"  Request URL: {response.url}")
print(f"  Status: {response.status_code}")
print()

# Example 2: API Key in headers
print("--- API Key in headers ---")
headers = {
    "X-API-Key": "your-secret-key-here",   # Some APIs want the key here
    "Accept": "application/json",
}
response = requests.get(f"{base_url}/posts/1", headers=headers, timeout=10)
print(f"  Status: {response.status_code}")
print()

# Example 3: Bearer Token
print("--- Bearer Token ---")
headers = {
    "Authorization": "Bearer your-jwt-token-here",
    "Accept": "application/json",
}
response = requests.get(f"{base_url}/posts/1", headers=headers, timeout=10)
print(f"  Status: {response.status_code}")
print()

# Example 4: Basic Auth (requests has built-in support!)
print("--- Basic Auth ---")
# requests.get(url, auth=("username", "password"))
# We won't run this since JSONPlaceholder doesn't need auth,
# but this is how you'd do it with a real API.
print("  Usage: requests.get(url, auth=('username', 'password'))")
print()

# IMPORTANT SECURITY NOTE:
print("!!! SECURITY WARNING !!!")
print("NEVER put real API keys directly in your code!")
print("Use environment variables or .env files instead.")
print("We'll learn how in Lesson 8.")
print()


# ---- Step 6: Practical Example -- Full API Client ----
print("=" * 55)
print("6. Practical Example: JSONPlaceholder Client")
print("=" * 55)


class SimpleAPIClient:
    """A simple client for the JSONPlaceholder API.

    An API client wraps the raw requests into clean, reusable methods.
    Instead of remembering URLs and parameters, you just call methods.
    """

    def __init__(self, base_url="https://jsonplaceholder.typicode.com"):
        self.base_url = base_url
        self.timeout = 10

    def _make_request(self, method, endpoint, **kwargs):
        """Internal helper to make requests with error handling."""
        url = f"{self.base_url}{endpoint}"
        kwargs.setdefault("timeout", self.timeout)

        try:
            response = requests.request(method, url, **kwargs)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.HTTPError as e:
            print(f"  HTTP Error: {e}")
            return None
        except requests.exceptions.RequestException as e:
            print(f"  Request failed: {e}")
            return None

    def get_posts(self, user_id=None, limit=5):
        """Get a list of posts, optionally filtered by user."""
        params = {"_limit": limit}
        if user_id:
            params["userId"] = user_id
        return self._make_request("GET", "/posts", params=params)

    def get_post(self, post_id):
        """Get a single post by ID."""
        return self._make_request("GET", f"/posts/{post_id}")

    def create_post(self, title, body, user_id=1):
        """Create a new post."""
        data = {"title": title, "body": body, "userId": user_id}
        return self._make_request("POST", "/posts", json=data)

    def get_comments(self, post_id):
        """Get comments for a specific post."""
        return self._make_request("GET", f"/posts/{post_id}/comments")

    def get_user(self, user_id):
        """Get a user by ID."""
        return self._make_request("GET", f"/users/{user_id}")


# Use the client:
client = SimpleAPIClient()

# Get posts
print("\n--- Fetching posts ---")
posts = client.get_posts(user_id=1, limit=3)
if posts:
    for post in posts:
        print(f"  [{post['id']}] {post['title'][:50]}...")

# Get a single post
print("\n--- Fetching post #5 ---")
post = client.get_post(5)
if post:
    print(f"  Title: {post['title']}")
    print(f"  Body:  {post['body'][:80]}...")

# Create a post
print("\n--- Creating a post ---")
new = client.create_post("My Python Post", "Created with the requests library!")
if new:
    print(f"  Created! ID: {new.get('id')}")

# Get comments
print("\n--- Fetching comments for post #1 ---")
comments = client.get_comments(1)
if comments:
    print(f"  Found {len(comments)} comments:")
    for comment in comments[:3]:
        print(f"    - {comment['name'][:40]}... by {comment['email']}")

# Get user info
print("\n--- Fetching user #1 ---")
user = client.get_user(1)
if user:
    print(f"  Name:    {user['name']}")
    print(f"  Email:   {user['email']}")
    print(f"  Company: {user['company']['name']}")
print()


# ---- Step 7: Pagination ----
print("=" * 55)
print("7. Pagination -- Getting Data in Pages")
print("=" * 55)
print("""
When an API has thousands of results, it doesn't send them all
at once. Instead, it sends them in PAGES (like search results).

Common pagination patterns:
  ?page=1&per_page=10     --> Page 1, 10 items per page
  ?offset=0&limit=10      --> Start at item 0, get 10 items
  ?_start=0&_limit=10     --> JSONPlaceholder's style
""")

# Paginate through posts:
print("--- Fetching posts page by page ---")
for page in range(1, 4):   # Pages 1, 2, 3
    params = {"_page": page, "_limit": 3}
    response = requests.get(f"{base_url}/posts", params=params, timeout=10)
    posts = response.json()
    print(f"  Page {page}: {[p['id'] for p in posts]}")
print()


# ---- Step 8: Rate Limiting ----
print("=" * 55)
print("8. Rate Limiting -- Don't Overwhelm the Server")
print("=" * 55)
print("""
Most APIs limit how many requests you can make per minute/hour.
If you exceed the limit, you get a 429 "Too Many Requests" error.

Best practices:
  1. Read the API docs to know the limits
  2. Add delays between requests (time.sleep())
  3. Cache responses so you don't re-fetch the same data
  4. Check for 429 status and wait before retrying
""")

import time

# Example: polite API usage with delays
print("--- Polite API usage ---")
for i in range(1, 4):
    response = requests.get(f"{base_url}/posts/{i}", timeout=10)
    post = response.json()
    print(f"  Post {i}: {post['title'][:40]}...")
    if i < 3:
        time.sleep(0.5)  # Be polite: wait half a second between requests
print()


# --- WHAT JUST HAPPENED? ---
# 1. An API is a defined way for programs to talk to each other.
#    Analogy: You (client) --> Waiter (API) --> Kitchen (server)
# 2. REST APIs use HTTP methods for different actions:
#    GET=Read, POST=Create, PUT=Update, PATCH=Partial Update, DELETE=Delete
# 3. Status codes tell you what happened:
#    2xx=Success, 4xx=Your mistake, 5xx=Server's mistake
# 4. Authentication verifies who you are:
#    API keys, Bearer tokens, Basic auth, OAuth
# 5. An API client class wraps requests into clean methods.
# 6. Pagination lets you fetch large datasets in chunks.
# 7. Rate limiting means "don't spam the server."


# --- KEY TAKEAWAYS ---
# 1. APIs are contracts: "Send this, get that"
# 2. REST uses: GET, POST, PUT, PATCH, DELETE
# 3. Status codes: 200=OK, 201=Created, 404=Not Found, 500=Server Error
# 4. Always handle errors (try/except + raise_for_status)
# 5. Never hardcode API keys -- use environment variables
# 6. Be polite: respect rate limits, set timeouts, cache when possible
# 7. Build reusable API clients with classes


# --- TRY IT YOURSELF ---
# 1. Use the SimpleAPIClient to fetch all users and print their names.
# 2. Add a `delete_post(post_id)` method to the SimpleAPIClient class.
# 3. Fetch comments for posts 1-5 and find which post has the most comments.
# 4. Add pagination: fetch ALL 100 posts, 10 at a time, and count them.
# 5. Challenge: Add a `search_posts(query)` method that fetches all posts
#    and filters them by title containing the query string.
