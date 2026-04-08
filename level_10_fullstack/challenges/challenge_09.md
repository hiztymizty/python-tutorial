# Level 10 - Challenge 9: Fetch Data on Mount with useEffect

## Task
Build a component that fetches a list of users from an API when the component first appears on screen, and displays them in a styled list with loading and error states.

### Requirements
1. Create a `UserList` component that:
   - Fetches users from `https://jsonplaceholder.typicode.com/users` when it mounts.
   - Displays a "Loading..." message while the data is being fetched.
   - Displays the list of users once loaded (show name, email, and city).
   - Displays an error message if the fetch fails.
2. Use the `useEffect` hook to trigger the fetch on mount.
3. Use `useState` to manage three pieces of state: `users`, `loading`, and `error`.
4. Style the user list as cards or rows.

## Hints
- `useEffect(() => { ... }, [])` — the empty dependency array `[]` means "run this effect once, when the component mounts." Without the empty array, it would run on every render.
- You cannot make `useEffect`'s callback function `async` directly. Instead, define an async function inside the effect and call it.
- Set `loading` to `true` before fetching, then set it to `false` in `finally`.
- Check `response.ok` before calling `.json()` — if it is false, throw an error.

## Starter Code
```javascript
// UserList.jsx
import { useState, useEffect } from "react";

function UserList() {
  // TODO: Create state for users (empty array), loading (true), error (null)

  // TODO: useEffect to fetch users on mount

  // TODO: Render loading state
  // TODO: Render error state
  // TODO: Render user list

  return (
    <div>
      <h2>User Directory</h2>
      {/* TODO: Conditional rendering based on state */}
    </div>
  );
}

export default UserList;
```

```javascript
// App.jsx
import UserList from "./UserList";

function App() {
  return (
    <div style={{ padding: "40px", fontFamily: "Arial, sans-serif" }}>
      <h1>JSONPlaceholder Users</h1>
      <UserList />
    </div>
  );
}

export default App;
```

## Expected Result
1. When the page first loads, you see: **"Loading..."**
2. After a moment, the loading message disappears and 10 user cards appear:

```
User Directory

┌────────────────────────────────────┐
│  Leanne Graham                     │
│  Email: Sincere@april.biz          │
│  City: Gwenborough                 │
└────────────────────────────────────┘

┌────────────────────────────────────┐
│  Ervin Howell                      │
│  Email: Shanna@melissa.tv          │
│  City: Wisokyburgh                 │
└────────────────────────────────────┘

  ... (8 more users)
```

3. If you change the URL to something invalid, you see an error message in red.

---

## Solution
<details>
<summary>Click to reveal solution</summary>

```javascript
// UserList.jsx
import { useState, useEffect } from "react";

function UserList() {
  const [users, setUsers] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    async function fetchUsers() {
      try {
        const response = await fetch(
          "https://jsonplaceholder.typicode.com/users"
        );
        if (!response.ok) {
          throw new Error(`HTTP error! Status: ${response.status}`);
        }
        const data = await response.json();
        setUsers(data);
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    }

    fetchUsers();
  }, []);

  const containerStyle = {
    maxWidth: "600px",
  };

  const cardStyle = {
    border: "1px solid #e0e0e0",
    borderRadius: "10px",
    padding: "16px 20px",
    marginBottom: "12px",
    backgroundColor: "#fff",
    boxShadow: "0 1px 3px rgba(0,0,0,0.06)",
  };

  const nameStyle = {
    margin: "0 0 6px 0",
    fontSize: "1.15rem",
    color: "#2c3e50",
  };

  const detailStyle = {
    margin: "2px 0",
    fontSize: "0.95rem",
    color: "#666",
  };

  const errorStyle = {
    color: "#e74c3c",
    backgroundColor: "#fdeaea",
    padding: "12px 16px",
    borderRadius: "8px",
    border: "1px solid #e74c3c",
  };

  const loadingStyle = {
    fontSize: "1.2rem",
    color: "#888",
    padding: "20px 0",
  };

  if (loading) {
    return (
      <div style={containerStyle}>
        <h2>User Directory</h2>
        <p style={loadingStyle}>Loading...</p>
      </div>
    );
  }

  if (error) {
    return (
      <div style={containerStyle}>
        <h2>User Directory</h2>
        <p style={errorStyle}>Error: {error}</p>
      </div>
    );
  }

  return (
    <div style={containerStyle}>
      <h2>User Directory</h2>
      {users.map((user) => (
        <div key={user.id} style={cardStyle}>
          <h3 style={nameStyle}>{user.name}</h3>
          <p style={detailStyle}>Email: {user.email}</p>
          <p style={detailStyle}>City: {user.address.city}</p>
        </div>
      ))}
    </div>
  );
}

export default UserList;
```

```javascript
// App.jsx
import UserList from "./UserList";

function App() {
  return (
    <div
      style={{
        padding: "40px",
        fontFamily: "Arial, sans-serif",
        backgroundColor: "#fafbfc",
        minHeight: "100vh",
      }}
    >
      <h1>JSONPlaceholder Users</h1>
      <UserList />
    </div>
  );
}

export default App;
```

### Explanation
- **`useState([])`**, **`useState(true)`**, **`useState(null)`** set up three independent state variables. `users` starts as an empty array (so `.map()` works even before data loads). `loading` starts as `true` (we are loading immediately). `error` starts as `null` (no error yet).
- **`useEffect(() => { ... }, [])`** runs the callback function once, right after the component first renders. The empty dependency array `[]` is the key: it tells React "this effect has no dependencies, so only run it once." Without `[]`, the effect would run after every render, causing an infinite loop of fetching.
- **`async function fetchUsers() { ... }` inside `useEffect`** is necessary because `useEffect`'s callback cannot be `async` directly (it must return either nothing or a cleanup function, not a Promise). So we define an async function inside and immediately call it.
- **`try/catch/finally`** handles the three outcomes: success (set users), failure (set error), and always (stop loading). The `finally` block runs regardless of success or failure, which is the right place to set `loading` to `false`.
- **`if (!response.ok) throw new Error(...)`** handles HTTP errors. Remember that `fetch` does not throw on 404 or 500 errors — it only throws on network failures. We manually check `response.ok` and throw if the status code indicates an error.
- **Early returns for loading and error** are a common React pattern. If we are loading, we return the loading UI immediately and skip the rest. If there is an error, we return the error UI. Only if neither is true do we render the full user list. This avoids deeply nested ternary operators.
- **`user.address.city`** accesses a nested property. The JSONPlaceholder user objects have an `address` object with a `city` field inside it.
- **`key={user.id}`** uses the actual user ID from the API, which is a stable and unique identifier. This is better than using the array index.
</details>
