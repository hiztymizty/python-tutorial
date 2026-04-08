# Level 10 - Lesson 11: Fetching Data in React

> **Real-life analogy:** Imagine a restaurant menu board that automatically updates. When the restaurant opens (component mounts), the board fetches today's specials from the kitchen. While waiting, it shows "Loading...". If the kitchen sends the specials, they appear on the board. If the kitchen is closed, it shows "Sorry, no specials today." That's exactly how data fetching works in React.

## What You'll Learn
- How to fetch data from an API inside a React component
- Using `fetch()` inside `useEffect`
- Managing loading, error, and success states
- Displaying fetched data
- Using axios as an alternative to fetch
- A complete practical example

---

## 1. The Pattern: fetch + useEffect + useState

Every data-fetching component follows this pattern:

```jsx
import { useState, useEffect } from "react";

function MyComponent() {
    const [data, setData] = useState(null);       // The fetched data
    const [loading, setLoading] = useState(true);  // Are we still loading?
    const [error, setError] = useState(null);      // Did something go wrong?

    useEffect(() => {
        fetch("https://api.example.com/data")
            .then((response) => {
                if (!response.ok) throw new Error("Failed to fetch");
                return response.json();
            })
            .then((data) => {
                setData(data);
                setLoading(false);
            })
            .catch((error) => {
                setError(error.message);
                setLoading(false);
            });
    }, []);  // Empty array = fetch once on mount

    if (loading) return <p>Loading...</p>;
    if (error) return <p>Error: {error}</p>;

    return <div>{/* Display your data here */}</div>;
}
```

This is the **most important pattern in React data fetching**. Let's break it down piece by piece.

---

## 2. Step-by-Step: Fetching Users

```jsx
import { useState, useEffect } from "react";

function UserList() {
    // Step 1: Set up state
    const [users, setUsers] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    // Step 2: Fetch data on mount
    useEffect(() => {
        const fetchUsers = async () => {
            try {
                const response = await fetch(
                    "https://jsonplaceholder.typicode.com/users"
                );
                
                if (!response.ok) {
                    throw new Error(`HTTP error! Status: ${response.status}`);
                }
                
                const data = await response.json();
                setUsers(data);          // Store the data
            } catch (err) {
                setError(err.message);   // Store the error
            } finally {
                setLoading(false);       // Done loading either way
            }
        };

        fetchUsers();
    }, []);

    // Step 3: Handle loading state
    if (loading) {
        return <p>Loading users...</p>;
    }

    // Step 4: Handle error state
    if (error) {
        return <p style={{ color: "red" }}>Error: {error}</p>;
    }

    // Step 5: Display the data
    return (
        <div>
            <h1>Users ({users.length})</h1>
            <ul>
                {users.map((user) => (
                    <li key={user.id}>
                        <strong>{user.name}</strong> - {user.email}
                    </li>
                ))}
            </ul>
        </div>
    );
}

export default UserList;
```

### What Happens in Order

```
1. Component mounts (appears on screen)
2. Initial render: loading=true → shows "Loading users..."
3. useEffect fires → starts fetching data
4. ... waiting for API response ...
5a. SUCCESS: setUsers(data), setLoading(false) → re-render shows user list
5b. FAILURE: setError(message), setLoading(false) → re-render shows error
```

---

## 3. Fetching When a Value Changes

Sometimes you need to re-fetch when a prop or state changes:

```jsx
import { useState, useEffect } from "react";

function UserProfile({ userId }) {
    const [user, setUser] = useState(null);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    useEffect(() => {
        // Reset states when userId changes
        setLoading(true);
        setError(null);
        setUser(null);

        const fetchUser = async () => {
            try {
                const response = await fetch(
                    `https://jsonplaceholder.typicode.com/users/${userId}`
                );
                if (!response.ok) throw new Error("User not found");
                const data = await response.json();
                setUser(data);
            } catch (err) {
                setError(err.message);
            } finally {
                setLoading(false);
            }
        };

        fetchUser();
    }, [userId]);  // Re-fetch when userId changes!

    if (loading) return <p>Loading user...</p>;
    if (error) return <p>Error: {error}</p>;
    if (!user) return <p>No user found</p>;

    return (
        <div>
            <h2>{user.name}</h2>
            <p>Email: {user.email}</p>
            <p>Phone: {user.phone}</p>
            <p>Website: {user.website}</p>
        </div>
    );
}

// Parent component that changes the userId
function App() {
    const [selectedId, setSelectedId] = useState(1);

    return (
        <div>
            <h1>User Browser</h1>
            <div>
                {[1, 2, 3, 4, 5].map((id) => (
                    <button
                        key={id}
                        onClick={() => setSelectedId(id)}
                        style={{ 
                            fontWeight: selectedId === id ? "bold" : "normal",
                            margin: "4px"
                        }}
                    >
                        User {id}
                    </button>
                ))}
            </div>
            <UserProfile userId={selectedId} />
        </div>
    );
}
```

---

## 4. POST Request: Sending Data

```jsx
import { useState } from "react";

function CreatePost() {
    const [title, setTitle] = useState("");
    const [body, setBody] = useState("");
    const [submitting, setSubmitting] = useState(false);
    const [result, setResult] = useState(null);
    const [error, setError] = useState(null);

    const handleSubmit = async (event) => {
        event.preventDefault();
        setSubmitting(true);
        setError(null);

        try {
            const response = await fetch(
                "https://jsonplaceholder.typicode.com/posts",
                {
                    method: "POST",
                    headers: {
                        "Content-Type": "application/json",
                    },
                    body: JSON.stringify({
                        title: title,
                        body: body,
                        userId: 1,
                    }),
                }
            );

            if (!response.ok) throw new Error("Failed to create post");

            const data = await response.json();
            setResult(data);
            setTitle("");
            setBody("");
        } catch (err) {
            setError(err.message);
        } finally {
            setSubmitting(false);
        }
    };

    return (
        <div>
            <h2>Create a Post</h2>
            
            <form onSubmit={handleSubmit}>
                <input
                    type="text"
                    value={title}
                    onChange={(e) => setTitle(e.target.value)}
                    placeholder="Post title"
                    required
                />
                <br />
                <textarea
                    value={body}
                    onChange={(e) => setBody(e.target.value)}
                    placeholder="Post content"
                    rows={4}
                    required
                />
                <br />
                <button type="submit" disabled={submitting}>
                    {submitting ? "Creating..." : "Create Post"}
                </button>
            </form>

            {error && <p style={{ color: "red" }}>Error: {error}</p>}
            
            {result && (
                <div style={{ background: "#e8f5e9", padding: "16px", marginTop: "16px" }}>
                    <h3>Post Created!</h3>
                    <p>ID: {result.id}</p>
                    <p>Title: {result.title}</p>
                </div>
            )}
        </div>
    );
}
```

---

## 5. Using Axios (Alternative to fetch)

**Axios** is a popular library that makes HTTP requests simpler. It's like Python's `requests` library -- cleaner and more features than the built-in option.

### Install Axios
```bash
npm install axios
```

### Axios vs fetch

```jsx
// With fetch (built-in)
const response = await fetch("https://api.example.com/users");
if (!response.ok) throw new Error("Failed");
const data = await response.json();  // Need to manually parse JSON

// With axios (cleaner!)
import axios from "axios";
const response = await axios.get("https://api.example.com/users");
const data = response.data;  // Already parsed! And auto-throws on errors
```

### Key Differences

| Feature | fetch | axios |
|---------|-------|-------|
| Built-in | Yes | No (install required) |
| JSON parsing | Manual (`.json()`) | Automatic (`.data`) |
| Error handling | Need to check `.ok` | Auto-throws on 4xx/5xx |
| Request cancellation | AbortController | Built-in CancelToken |
| Interceptors | No | Yes |

### Axios Example

```jsx
import { useState, useEffect } from "react";
import axios from "axios";

function UserList() {
    const [users, setUsers] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    useEffect(() => {
        const fetchUsers = async () => {
            try {
                // So much simpler than fetch!
                const response = await axios.get(
                    "https://jsonplaceholder.typicode.com/users"
                );
                setUsers(response.data);  // data is already parsed
            } catch (err) {
                setError(err.message);    // axios throws automatically on errors
            } finally {
                setLoading(false);
            }
        };

        fetchUsers();
    }, []);

    if (loading) return <p>Loading...</p>;
    if (error) return <p>Error: {error}</p>;

    return (
        <ul>
            {users.map((user) => (
                <li key={user.id}>{user.name}</li>
            ))}
        </ul>
    );
}
```

### Axios POST Request
```jsx
// With axios -- so clean!
const response = await axios.post("https://api.example.com/posts", {
    title: "My Post",
    body: "Content here",
    userId: 1
});
// No need to set headers or JSON.stringify!
```

### Python Comparison

```python
# Python requests (very similar to axios!)
import requests

# GET
response = requests.get("https://api.example.com/users")
data = response.json()

# POST
response = requests.post("https://api.example.com/posts", json={
    "title": "My Post",
    "body": "Content here"
})
```

If you've used Python's `requests` library, axios will feel very familiar.

---

## 6. Complete Practical Example: GitHub User Search

```jsx
import { useState, useEffect } from "react";

function GitHubSearch() {
    const [searchTerm, setSearchTerm] = useState("");
    const [users, setUsers] = useState([]);
    const [loading, setLoading] = useState(false);
    const [error, setError] = useState(null);

    // Debounced search: wait 500ms after typing stops
    useEffect(() => {
        if (searchTerm.length < 2) {
            setUsers([]);
            return;
        }

        setLoading(true);
        setError(null);

        const timerId = setTimeout(async () => {
            try {
                const response = await fetch(
                    `https://api.github.com/search/users?q=${searchTerm}&per_page=10`
                );
                if (!response.ok) throw new Error("Search failed");
                const data = await response.json();
                setUsers(data.items || []);
            } catch (err) {
                setError(err.message);
            } finally {
                setLoading(false);
            }
        }, 500);

        // Cleanup: cancel the timer if user types again within 500ms
        return () => clearTimeout(timerId);
    }, [searchTerm]);

    return (
        <div style={{ maxWidth: "600px", margin: "0 auto", padding: "20px" }}>
            <h1>GitHub User Search</h1>
            
            <input
                type="text"
                value={searchTerm}
                onChange={(e) => setSearchTerm(e.target.value)}
                placeholder="Search GitHub users..."
                style={{ width: "100%", padding: "12px", fontSize: "16px" }}
            />

            {loading && <p>Searching...</p>}
            {error && <p style={{ color: "red" }}>Error: {error}</p>}

            <div style={{ marginTop: "20px" }}>
                {users.map((user) => (
                    <div
                        key={user.id}
                        style={{
                            display: "flex",
                            alignItems: "center",
                            padding: "12px",
                            borderBottom: "1px solid #eee",
                        }}
                    >
                        <img
                            src={user.avatar_url}
                            alt={user.login}
                            style={{ width: "48px", height: "48px", borderRadius: "50%" }}
                        />
                        <div style={{ marginLeft: "12px" }}>
                            <strong>{user.login}</strong>
                            <br />
                            <a
                                href={user.html_url}
                                target="_blank"
                                rel="noopener noreferrer"
                            >
                                View Profile
                            </a>
                        </div>
                    </div>
                ))}
            </div>

            {searchTerm.length >= 2 && !loading && users.length === 0 && (
                <p>No users found for "{searchTerm}"</p>
            )}
        </div>
    );
}

export default GitHubSearch;
```

---

## 7. Data Fetching Best Practices

### Always Handle All Three States
```jsx
const [data, setData] = useState(null);
const [loading, setLoading] = useState(true);
const [error, setError] = useState(null);
```

### Show Meaningful Loading States
```jsx
// Basic
if (loading) return <p>Loading...</p>;

// Better -- with a spinner or skeleton
if (loading) return <div className="spinner">Loading...</div>;
```

### Show Meaningful Errors
```jsx
// Basic
if (error) return <p>Error: {error}</p>;

// Better -- with a retry button
if (error) return (
    <div>
        <p>Something went wrong: {error}</p>
        <button onClick={() => window.location.reload()}>Try Again</button>
    </div>
);
```

### Handle Empty Data
```jsx
if (!loading && data.length === 0) {
    return <p>No items found.</p>;
}
```

---

## Key Takeaways

1. **The core pattern:** `useState` for data/loading/error + `useEffect` with `fetch` or `axios`
2. **Always handle three states:** loading, error, and success
3. **Empty dependency array `[]`** fetches once on mount; **`[value]`** re-fetches when value changes
4. **Define async function inside useEffect** -- don't make the effect callback itself async
5. **Axios** is simpler than `fetch`: automatic JSON parsing, automatic error throwing
6. **Disable buttons** during submission to prevent double-submits
7. **Debounce search inputs** to avoid making too many API requests
8. Use **`response.ok`** with fetch to check for HTTP errors (axios does this automatically)

---

## Try It Yourself

1. Fetch and display a list of posts from `https://jsonplaceholder.typicode.com/posts`
2. Add a loading spinner and error message to the above
3. Add a button that fetches a random post (ID 1-100)
4. Build a form that POSTs a new item to the API and shows the response
5. Use axios instead of fetch to do the same thing -- notice how much cleaner it is
