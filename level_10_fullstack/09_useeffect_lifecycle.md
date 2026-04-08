# Level 10 - Lesson 9: useEffect and Component Lifecycle

> **Real-life analogy:** Think of a useEffect like a standing instruction: "Whenever the temperature changes, adjust the thermostat." You set it up once, and it automatically runs whenever the specified condition changes. You can also say "When I first arrive, turn on the lights" (runs once on mount) or "When I leave, turn off everything" (cleanup).

## What You'll Learn
- What useEffect is and why we need it
- Running code when a component first appears (mount)
- Running code when specific values change
- Cleanup functions (turning things off when done)
- Common useEffect patterns
- The dependency array explained clearly

---

## 1. What Is useEffect?

`useEffect` is a React Hook that lets you run **side effects** in your components. A side effect is anything that interacts with the outside world:

- Fetching data from an API
- Setting up a timer
- Updating the page title
- Subscribing to events
- Manually changing the DOM (rare in React)

### Why Can't We Just Do This in the Component Body?

```jsx
// BAD -- side effect in the component body
function UserProfile({ userId }) {
    // This runs EVERY time the component renders
    // Which causes a re-render, which runs this again... infinite loop!
    fetch(`/api/users/${userId}`)
        .then(res => res.json())
        .then(data => setUser(data));

    return <div>...</div>;
}
```

`useEffect` gives you control over WHEN side effects run.

---

## 2. Basic Syntax

```jsx
import { useEffect } from "react";

useEffect(() => {
    // This code runs as a side effect
    console.log("Effect ran!");
}, [/* dependency array */]);
```

The dependency array controls WHEN the effect runs. There are three patterns:

---

## 3. Pattern 1: Run on Every Render (No Dependency Array)

```jsx
useEffect(() => {
    console.log("I run after EVERY render");
});
// No second argument = runs every time
```

**When to use:** Almost never. This can cause performance issues.

---

## 4. Pattern 2: Run Only Once on Mount (Empty Dependency Array `[]`)

```jsx
useEffect(() => {
    console.log("I run ONCE when the component first appears");
}, []);  // Empty array = only on mount
```

> **"Mount"** means the component appears on the screen for the first time.

**When to use:** 
- Fetching initial data from an API
- Setting up event listeners
- Starting timers
- One-time initialization

### Example: Fetch Data on Mount

```jsx
import { useState, useEffect } from "react";

function UserList() {
    const [users, setUsers] = useState([]);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        // This runs once when the component appears
        fetch("https://jsonplaceholder.typicode.com/users")
            .then((response) => response.json())
            .then((data) => {
                setUsers(data);
                setLoading(false);
            });
    }, []);  // Empty array = only once

    if (loading) return <p>Loading...</p>;

    return (
        <ul>
            {users.map((user) => (
                <li key={user.id}>{user.name}</li>
            ))}
        </ul>
    );
}
```

### Example: Update Page Title on Mount

```jsx
useEffect(() => {
    document.title = "My Awesome App";
}, []);
```

---

## 5. Pattern 3: Run When Specific Values Change (`[value]`)

```jsx
useEffect(() => {
    console.log(`Count changed to: ${count}`);
}, [count]);  // Runs whenever 'count' changes
```

The effect runs:
1. Once on mount (first render)
2. Again whenever any value in the dependency array changes

### Example: Update Page Title When Count Changes

```jsx
import { useState, useEffect } from "react";

function Counter() {
    const [count, setCount] = useState(0);

    useEffect(() => {
        document.title = `Count: ${count}`;
        // Updates the browser tab title whenever count changes
    }, [count]);

    return (
        <div>
            <p>Count: {count}</p>
            <button onClick={() => setCount(count + 1)}>Increment</button>
        </div>
    );
}
```

### Example: Fetch Data When ID Changes

```jsx
import { useState, useEffect } from "react";

function UserProfile({ userId }) {
    const [user, setUser] = useState(null);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        setLoading(true);
        
        fetch(`https://jsonplaceholder.typicode.com/users/${userId}`)
            .then((response) => response.json())
            .then((data) => {
                setUser(data);
                setLoading(false);
            });
    }, [userId]);  // Re-fetches whenever userId changes!

    if (loading) return <p>Loading...</p>;
    if (!user) return <p>User not found</p>;

    return (
        <div>
            <h2>{user.name}</h2>
            <p>{user.email}</p>
        </div>
    );
}
```

### Multiple Dependencies

```jsx
useEffect(() => {
    // Runs when EITHER searchTerm OR category changes
    fetchProducts(searchTerm, category);
}, [searchTerm, category]);
```

---

## 6. The Dependency Array Explained Visually

```
useEffect(() => {
    // effect code
}, [a, b, c]);

Render 1: a=1, b=2, c=3 → Effect RUNS (first render always runs)
Render 2: a=1, b=2, c=3 → Effect SKIPPED (nothing changed)
Render 3: a=1, b=5, c=3 → Effect RUNS (b changed from 2 to 5)
Render 4: a=2, b=5, c=3 → Effect RUNS (a changed from 1 to 2)
Render 5: a=2, b=5, c=3 → Effect SKIPPED (nothing changed)
```

Think of it as: **"Run this effect whenever any of these values are different from last time."**

---

## 7. Cleanup Functions

Sometimes your effect sets something up that needs to be torn down. The cleanup function runs:
- Before the effect runs again (with new values)
- When the component is removed from the screen (unmount)

```jsx
useEffect(() => {
    // SETUP: runs when effect fires
    console.log("Setting up...");

    // CLEANUP: runs before next effect or on unmount
    return () => {
        console.log("Cleaning up...");
    };
}, [dependency]);
```

### Example: Timer (Interval)

```jsx
import { useState, useEffect } from "react";

function Timer() {
    const [seconds, setSeconds] = useState(0);

    useEffect(() => {
        // SETUP: Start a timer
        const intervalId = setInterval(() => {
            setSeconds((prev) => prev + 1);
        }, 1000);

        // CLEANUP: Stop the timer when component unmounts
        return () => {
            clearInterval(intervalId);
        };
    }, []);  // Empty array = set up once, clean up on unmount

    return <p>Time elapsed: {seconds} seconds</p>;
}
```

**Without cleanup**, the timer would keep running even after the component is removed from the page, causing a memory leak.

### Example: Window Event Listener

```jsx
import { useState, useEffect } from "react";

function WindowSize() {
    const [windowWidth, setWindowWidth] = useState(window.innerWidth);

    useEffect(() => {
        // SETUP: Listen for resize events
        const handleResize = () => {
            setWindowWidth(window.innerWidth);
        };

        window.addEventListener("resize", handleResize);

        // CLEANUP: Remove the listener
        return () => {
            window.removeEventListener("resize", handleResize);
        };
    }, []);

    return <p>Window width: {windowWidth}px</p>;
}
```

### Example: Debounced Search

```jsx
import { useState, useEffect } from "react";

function SearchInput() {
    const [searchTerm, setSearchTerm] = useState("");
    const [results, setResults] = useState([]);

    useEffect(() => {
        // Don't search if empty
        if (searchTerm === "") {
            setResults([]);
            return;
        }

        // Wait 500ms after user stops typing before searching
        const timerId = setTimeout(() => {
            fetch(`https://api.example.com/search?q=${searchTerm}`)
                .then((res) => res.json())
                .then((data) => setResults(data));
        }, 500);

        // CLEANUP: Cancel the timer if user types again within 500ms
        return () => clearTimeout(timerId);
    }, [searchTerm]);

    return (
        <div>
            <input
                value={searchTerm}
                onChange={(e) => setSearchTerm(e.target.value)}
                placeholder="Search..."
            />
            <ul>
                {results.map((result, i) => (
                    <li key={i}>{result.name}</li>
                ))}
            </ul>
        </div>
    );
}
```

---

## 8. useEffect with async/await

You cannot make the useEffect callback itself async. Instead, define an async function inside and call it:

```jsx
// BAD -- don't do this
useEffect(async () => {  // ERROR! useEffect can't be async
    const data = await fetch(url);
}, []);

// GOOD -- define async function inside
useEffect(() => {
    const fetchData = async () => {
        try {
            const response = await fetch("https://jsonplaceholder.typicode.com/users");
            const data = await response.json();
            setUsers(data);
        } catch (error) {
            setError(error.message);
        } finally {
            setLoading(false);
        }
    };

    fetchData();
}, []);
```

---

## 9. Common useEffect Patterns Summary

### Fetch data once
```jsx
useEffect(() => {
    fetch(url).then(res => res.json()).then(setData);
}, []);
```

### Fetch data when param changes
```jsx
useEffect(() => {
    fetch(`${url}/${id}`).then(res => res.json()).then(setData);
}, [id]);
```

### Set up a timer
```jsx
useEffect(() => {
    const id = setInterval(callback, 1000);
    return () => clearInterval(id);
}, []);
```

### Listen for window events
```jsx
useEffect(() => {
    window.addEventListener("resize", handler);
    return () => window.removeEventListener("resize", handler);
}, []);
```

### Update document title
```jsx
useEffect(() => {
    document.title = `(${count}) My App`;
}, [count]);
```

### Sync with localStorage
```jsx
useEffect(() => {
    localStorage.setItem("theme", theme);
}, [theme]);
```

---

## 10. Python Comparison

Python doesn't have a direct equivalent of useEffect, but the concept maps to other patterns:

```python
# Python: "do something when a value changes"
# There's no built-in way, but you might use:

# Property setter
class Component:
    def __init__(self):
        self._count = 0
    
    @property
    def count(self):
        return self._count
    
    @count.setter
    def count(self, value):
        self._count = value
        self.on_count_change()  # Side effect when count changes
    
    def on_count_change(self):
        print(f"Count changed to {self._count}")

# Or with __init__ for "on mount"
class MyComponent:
    def __init__(self):
        self.data = self.fetch_initial_data()  # Like useEffect([], ...)
    
    def __del__(self):
        self.cleanup()  # Like the cleanup function
```

---

## Key Takeaways

1. **`useEffect`** runs side effects (API calls, timers, event listeners) in a controlled way
2. **Empty dependency array `[]`** = run once when component appears (mount)
3. **Dependency array `[value]`** = run when `value` changes
4. **No dependency array** = run after every render (avoid this usually)
5. **Cleanup function** = returned from useEffect, runs before next effect or on unmount
6. **Never make the useEffect callback async** -- define an async function inside and call it
7. Always include all values used inside the effect in the dependency array
8. Think of it as: "Whenever X changes, do Y. When done, clean up Z."

---

## Try It Yourself

1. Create a component that fetches and displays a random joke from an API on mount
2. Create a component with an input -- update the page title to match what's typed
3. Create a stopwatch: starts counting seconds on mount, stops when unmounted
4. Create a component that shows the current window width, updating in real-time on resize
5. Create a "debounced search" that waits 300ms after typing stops before logging the search term
