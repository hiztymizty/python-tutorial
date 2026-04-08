# Level 10 - Lesson 3: Asynchronous JavaScript

> **Real-life analogy:** Imagine you're at a coffee shop. You walk up, order a latte, and... do you just stand there staring at the barista until it's ready? No! You sit down, check your phone, maybe chat with a friend. When your coffee is ready, they call your name. That's async code -- you start a task, do other things, and handle the result when it arrives.

## What You'll Learn
- What asynchronous code is and why it matters
- Promises (the foundation)
- `async`/`await` (the modern, clean way)
- The `fetch()` API for making HTTP requests
- Error handling with `try`/`catch`
- A practical example fetching real API data

---

## 1. Why Do We Need Async Code?

JavaScript runs in a **single thread** -- it can only do one thing at a time. But some operations are slow:

- Fetching data from a server (might take 1-2 seconds)
- Reading a file
- Waiting for a user timer

If JavaScript waited for each slow operation to finish before moving on, your entire web page would **freeze**. Nothing would be clickable, no animations would run, everything would stop.

### Synchronous (Blocking) -- The Problem
```javascript
// IMAGINARY synchronous code (this is NOT how JS works)
console.log("1. Starting...");
let data = fetchFromServer();  // Takes 2 seconds... everything FREEZES
console.log("2. Got data:", data);
console.log("3. Done!");
// Output: 1, then wait 2 sec, then 2, then 3
```

### Asynchronous (Non-Blocking) -- The Solution
```javascript
// Real async code
console.log("1. Starting...");
fetchFromServer().then(data => {  // Starts fetching, moves on immediately
    console.log("2. Got data:", data);
});
console.log("3. Moving on while waiting!");
// Output: 1, 3, then (after 2 sec) 2
```

Notice that "3" prints BEFORE "2"! JavaScript didn't wait -- it moved on and came back when the data arrived.

### Python Comparison
```python
# Python is synchronous by default
import requests
response = requests.get("https://api.example.com/data")  # Blocks here
data = response.json()  # Continues only after response arrives

# Python CAN do async with asyncio, but it's optional
import asyncio
async def fetch_data():
    # ... async code
    pass
```

**Key difference:** In Python, most code is synchronous (blocking). In JavaScript, anything involving network requests, timers, or I/O is asynchronous by default.

---

## 2. Promises -- The Foundation

A **Promise** is an object that represents a value that might not exist yet. It's like a receipt from the coffee shop -- it's a promise that you'll get your coffee eventually.

A Promise has three states:
- **Pending** -- still waiting (coffee is being made)
- **Fulfilled** -- success! (coffee is ready)
- **Rejected** -- something went wrong (they ran out of milk)

```javascript
// Creating a Promise (you rarely do this yourself, but good to understand)
const coffeePromise = new Promise((resolve, reject) => {
    // Simulate making coffee (takes 2 seconds)
    setTimeout(() => {
        const success = true;
        if (success) {
            resolve("Here's your latte!");  // Fulfilled!
        } else {
            reject("Sorry, machine is broken");  // Rejected!
        }
    }, 2000);
});

// Using the Promise
coffeePromise
    .then((coffee) => {
        console.log(coffee);  // "Here's your latte!" (after 2 sec)
    })
    .catch((error) => {
        console.log(error);   // Only runs if rejected
    });
```

### `.then()` Chaining
```javascript
fetch("https://api.example.com/user/1")
    .then((response) => response.json())    // Convert response to JSON
    .then((data) => console.log(data))       // Use the data
    .catch((error) => console.log(error));   // Handle any error
```

**But `.then()` chaining can get messy.** That's why we have `async`/`await`.

---

## 3. Async/Await -- The Modern Way

`async`/`await` is syntactic sugar that makes async code look and feel like synchronous code. It's built on top of Promises but is MUCH easier to read.

> **Analogy:** `.then()` chaining is like giving someone a list of instructions: "When you get the mail, THEN open it, THEN read the letter, THEN write a response." `async`/`await` is like writing those same instructions as a simple story: "Get the mail. Open it. Read the letter. Write a response." Same result, much easier to follow.

### The Basics

```javascript
// Mark a function as async
async function getData() {
    // await pauses THIS function until the Promise resolves
    // (but it does NOT block the rest of your program!)
    const response = await fetch("https://api.example.com/data");
    const data = await response.json();
    console.log(data);
}

getData();  // Call it
```

### Rules of async/await
1. You can only use `await` inside an `async` function
2. `async` functions always return a Promise
3. `await` pauses the function (not the whole program!) until the Promise resolves

### Arrow Function Version
```javascript
const getData = async () => {
    const response = await fetch("https://api.example.com/data");
    const data = await response.json();
    return data;
};
```

### Python Comparison
```python
# Python async/await (very similar syntax!)
import aiohttp
import asyncio

async def get_data():
    async with aiohttp.ClientSession() as session:
        response = await session.get("https://api.example.com/data")
        data = await response.json()
        return data

asyncio.run(get_data())
```

The syntax is almost identical! Python borrowed `async`/`await` from JavaScript (both borrowed from C#).

---

## 4. The `fetch()` API

`fetch()` is the built-in way to make HTTP requests in JavaScript. It's like Python's `requests.get()`, but asynchronous.

### Basic GET Request
```javascript
async function getUser() {
    const response = await fetch("https://jsonplaceholder.typicode.com/users/1");
    const user = await response.json();
    console.log(user);
}

getUser();
// Output: { id: 1, name: "Leanne Graham", username: "Bret", ... }
```

### Why Two `await`s?

1. `await fetch(url)` -- waits for the server to respond (gives you a Response object)
2. `await response.json()` -- waits to parse the response body as JSON

It's two steps because the response might be huge, and parsing it also takes time.

### POST Request (Sending Data)
```javascript
async function createUser(userData) {
    const response = await fetch("https://jsonplaceholder.typicode.com/users", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(userData)  // Convert JS object to JSON string
    });
    
    const newUser = await response.json();
    console.log("Created:", newUser);
}

createUser({ name: "Alice", email: "alice@example.com" });
```

### Python Comparison
```python
import requests

# GET
response = requests.get("https://jsonplaceholder.typicode.com/users/1")
user = response.json()

# POST
response = requests.post(
    "https://jsonplaceholder.typicode.com/users",
    json={"name": "Alice", "email": "alice@example.com"}
)
new_user = response.json()
```

### Other HTTP Methods
```javascript
// PUT (update)
await fetch(url, {
    method: "PUT",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(updatedData)
});

// DELETE
await fetch(url, {
    method: "DELETE"
});
```

---

## 5. Error Handling with try/catch

Network requests can fail -- the server might be down, the URL might be wrong, or you might have no internet. Always handle errors!

```javascript
async function getUser(id) {
    try {
        const response = await fetch(`https://jsonplaceholder.typicode.com/users/${id}`);
        
        // Check if the response was OK (status 200-299)
        if (!response.ok) {
            throw new Error(`HTTP error! Status: ${response.status}`);
        }
        
        const user = await response.json();
        console.log("User:", user.name);
        return user;
        
    } catch (error) {
        console.error("Failed to fetch user:", error.message);
        return null;  // Return null so the rest of the program can handle it
    }
}

// Usage
const user = await getUser(1);    // Works fine
const nobody = await getUser(999); // Handles error gracefully
```

### Python Comparison
```python
try:
    response = requests.get(f"https://jsonplaceholder.typicode.com/users/{id}")
    response.raise_for_status()  # Raises exception for 4xx/5xx
    user = response.json()
    print("User:", user["name"])
    return user
except requests.RequestException as error:
    print(f"Failed to fetch user: {error}")
    return None
```

### Common Error Patterns

```javascript
// Pattern 1: Loading states (very common in React!)
async function loadData() {
    let loading = true;
    let error = null;
    let data = null;
    
    try {
        const response = await fetch("https://api.example.com/data");
        data = await response.json();
    } catch (err) {
        error = err.message;
    } finally {
        loading = false;  // Runs whether success or failure
    }
    
    return { data, error, loading };
}

// Pattern 2: Retry logic
async function fetchWithRetry(url, retries = 3) {
    for (let i = 0; i < retries; i++) {
        try {
            const response = await fetch(url);
            return await response.json();
        } catch (error) {
            console.log(`Attempt ${i + 1} failed. Retrying...`);
            if (i === retries - 1) throw error;  // Give up after last retry
        }
    }
}
```

---

## 6. Practical Example: Building a User Directory

Let's put it all together with a real example:

```javascript
// ============================
// Fetch and display users
// ============================

async function fetchUsers() {
    try {
        console.log("Fetching users...");
        
        const response = await fetch("https://jsonplaceholder.typicode.com/users");
        
        if (!response.ok) {
            throw new Error(`HTTP error! Status: ${response.status}`);
        }
        
        const users = await response.json();
        
        // Use array methods to process the data!
        const userSummaries = users
            .map((user) => ({
                name: user.name,
                email: user.email,
                city: user.address.city
            }))
            .filter((user) => user.city !== "")  // Only users with a city
            .sort((a, b) => a.name.localeCompare(b.name));  // Sort by name
        
        console.log("Users found:", userSummaries.length);
        userSummaries.forEach((user) => {
            console.log(`  ${user.name} (${user.email}) - ${user.city}`);
        });
        
        return userSummaries;
        
    } catch (error) {
        console.error("Failed to load users:", error.message);
        return [];
    }
}

// Run it!
fetchUsers();
```

### Multiple Requests at Once

Sometimes you need data from multiple sources. Use `Promise.all()` to run them in parallel:

```javascript
async function getDashboardData() {
    try {
        // These three requests run AT THE SAME TIME
        const [usersResponse, postsResponse, todosResponse] = await Promise.all([
            fetch("https://jsonplaceholder.typicode.com/users"),
            fetch("https://jsonplaceholder.typicode.com/posts"),
            fetch("https://jsonplaceholder.typicode.com/todos")
        ]);
        
        // Parse all responses
        const [users, posts, todos] = await Promise.all([
            usersResponse.json(),
            postsResponse.json(),
            todosResponse.json()
        ]);
        
        console.log(`${users.length} users`);
        console.log(`${posts.length} posts`);
        console.log(`${todos.length} todos`);
        
        return { users, posts, todos };
        
    } catch (error) {
        console.error("Dashboard load failed:", error.message);
    }
}
```

```python
# Python equivalent (with asyncio)
import asyncio
import aiohttp

async def get_dashboard_data():
    async with aiohttp.ClientSession() as session:
        users_task = session.get("https://jsonplaceholder.typicode.com/users")
        posts_task = session.get("https://jsonplaceholder.typicode.com/posts")
        todos_task = session.get("https://jsonplaceholder.typicode.com/todos")
        
        users_resp, posts_resp, todos_resp = await asyncio.gather(
            users_task, posts_task, todos_task
        )
```

---

## Quick Reference

| Concept | JavaScript | Python |
|---------|-----------|--------|
| Make HTTP GET | `await fetch(url)` | `requests.get(url)` |
| Parse JSON | `await response.json()` | `response.json()` |
| POST with data | `fetch(url, {method: "POST", body: ...})` | `requests.post(url, json=...)` |
| Error handling | `try { } catch (e) { }` | `try: ... except Exception as e:` |
| Async function | `async function f() {}` | `async def f():` |
| Wait for result | `await somePromise` | `await some_coroutine` |
| Parallel calls | `Promise.all([...])` | `asyncio.gather(...)` |

---

## Key Takeaways

1. **Async code** lets JavaScript do other things while waiting for slow operations (like network requests)
2. **Promises** are objects representing future values -- they can be pending, fulfilled, or rejected
3. **`async`/`await`** makes async code look like regular code -- much easier to read than `.then()` chains
4. **`fetch()`** is the built-in way to make HTTP requests -- it returns a Promise
5. **Always use `try`/`catch`** with async code -- network requests can fail
6. **`response.json()`** is also async -- you need to `await` it too
7. **`Promise.all()`** runs multiple async operations in parallel for better performance

---

## Try It Yourself

1. Write an async function that fetches a single user from `https://jsonplaceholder.typicode.com/users/1` and prints their name
2. Write an async function that fetches all posts from `https://jsonplaceholder.typicode.com/posts` and filters them to show only posts by user 1
3. Add proper error handling with `try`/`catch` to both functions above
4. Use `Promise.all()` to fetch a user AND their posts at the same time
5. Write a function that sends a POST request to `https://jsonplaceholder.typicode.com/posts` with a title and body
