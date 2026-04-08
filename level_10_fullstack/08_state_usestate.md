# Level 10 - Lesson 8: State and useState

> **Real-life analogy:** Imagine a whiteboard in a classroom. The teacher writes the current score: "Team A: 3". When Team A scores again, the teacher erases "3" and writes "4". Everyone can see the updated score instantly. In React, **state** is the whiteboard -- it holds data that changes over time, and when you update it, the screen re-renders to show the new value.

## What You'll Learn
- What state is and why we need it
- How to use `useState` -- React's state hook
- How state updates trigger re-renders
- Common state patterns (counter, toggle, text input, arrays, objects)
- Rules and gotchas of state

---

## 1. What Is State?

**State** is data that changes over time and affects what your component displays.

Examples of state:
- A counter value (0, 1, 2, 3...)
- Whether a menu is open or closed (true/false)
- Text typed into an input field ("hello...")
- A list of todo items (can grow and shrink)
- Whether data is loading (true/false)

### Props vs State

| | Props | State |
|---|-------|-------|
| Passed from | Parent to child | Created inside the component |
| Mutable? | No (read-only) | Yes (can be updated) |
| Triggers re-render? | When parent re-renders | When updated with setter |
| Analogy | Recipe ingredients (given to you) | Notes on your whiteboard (you control) |

### Why Can't We Just Use Regular Variables?

```jsx
// THIS DOES NOT WORK!
function Counter() {
    let count = 0;  // Regular variable

    const handleClick = () => {
        count = count + 1;  // We change it, but...
        console.log(count); // This shows the new value in console
    };

    return (
        <div>
            <p>Count: {count}</p>  {/* This NEVER updates on screen! */}
            <button onClick={handleClick}>Add</button>
        </div>
    );
}
```

**Why doesn't it work?** React doesn't know the variable changed. It has no reason to update the screen. Regular variables don't trigger re-renders. That's what `useState` is for.

---

## 2. useState -- The Basics

`useState` is a React **Hook** (a special function that gives your component superpowers).

```jsx
import { useState } from "react";

function Counter() {
    // Declare a state variable
    const [count, setCount] = useState(0);
    //     ^^^^^  ^^^^^^^^           ^
    //     |      |                  |
    //     |      |                  Initial value
    //     |      Function to UPDATE the value
    //     The CURRENT value

    return (
        <div>
            <p>Count: {count}</p>
            <button onClick={() => setCount(count + 1)}>
                Add One
            </button>
        </div>
    );
}
```

### Breaking It Down Step by Step

```jsx
const [count, setCount] = useState(0);
```

1. `useState(0)` -- creates a state variable with initial value `0`
2. It returns an array with exactly two items: `[currentValue, setterFunction]`
3. `const [count, setCount]` -- array destructuring (from Lesson 2!) gives them names
4. `count` -- the current value (starts at `0`)
5. `setCount` -- a function to update the value

### The Update Cycle

```
1. User clicks button
        |
        v
2. onClick fires: setCount(count + 1)
        |
        v
3. React updates the state value
        |
        v
4. React RE-RENDERS the component (calls the function again)
        |
        v
5. The new value of count is displayed on screen
```

### Python Analogy

```python
# Python doesn't have state in the same way, but conceptually:
class Counter:
    def __init__(self):
        self.count = 0  # Initial state
    
    def increment(self):
        self.count += 1  # Update state
        self.render()    # Re-render (React does this automatically!)
    
    def render(self):
        print(f"Count: {self.count}")
```

---

## 3. Naming Convention

The naming convention for state is:

```jsx
const [thing, setThing] = useState(initialValue);
```

Examples:
```jsx
const [count, setCount] = useState(0);
const [name, setName] = useState("");
const [isOpen, setIsOpen] = useState(false);
const [items, setItems] = useState([]);
const [user, setUser] = useState(null);
const [formData, setFormData] = useState({ email: "", password: "" });
```

Always use `set` + the variable name in PascalCase.

---

## 4. Example: Counter

A classic example to solidify the concept:

```jsx
import { useState } from "react";

function Counter() {
    const [count, setCount] = useState(0);

    const increment = () => setCount(count + 1);
    const decrement = () => setCount(count - 1);
    const reset = () => setCount(0);

    return (
        <div>
            <h1>Counter: {count}</h1>
            <button onClick={decrement}>-1</button>
            <button onClick={reset}>Reset</button>
            <button onClick={increment}>+1</button>
        </div>
    );
}

export default Counter;
```

---

## 5. Example: Toggle (Boolean State)

```jsx
import { useState } from "react";

function ToggleMessage() {
    const [isVisible, setIsVisible] = useState(false);

    const toggle = () => setIsVisible(!isVisible);
    // !isVisible flips true to false, or false to true

    return (
        <div>
            <button onClick={toggle}>
                {isVisible ? "Hide" : "Show"} Message
            </button>
            
            {isVisible && (
                <p>This is a secret message! You found it.</p>
            )}
        </div>
    );
}
```

### What's `{isVisible && <p>...</p>}`?

This is **conditional rendering**. In JavaScript:
- `true && <p>Hello</p>` evaluates to `<p>Hello</p>` (shows it)
- `false && <p>Hello</p>` evaluates to `false` (React shows nothing)

It's like a short `if` statement. If `isVisible` is true, show the `<p>`. Otherwise, show nothing.

### Other Ways to Conditionally Render

```jsx
// Method 1: && (show or nothing)
{isLoggedIn && <Dashboard />}

// Method 2: Ternary (show one OR the other)
{isLoggedIn ? <Dashboard /> : <LoginForm />}

// Method 3: Early return (in the component itself)
function Dashboard({ user }) {
    if (!user) {
        return <p>Please log in.</p>;
    }
    return <h1>Welcome, {user.name}!</h1>;
}
```

---

## 6. Example: Input Field (String State)

```jsx
import { useState } from "react";

function NameInput() {
    const [name, setName] = useState("");

    return (
        <div>
            <input
                type="text"
                value={name}
                onChange={(event) => setName(event.target.value)}
                placeholder="Type your name..."
            />
            <p>Hello, {name || "stranger"}!</p>
            <p>Character count: {name.length}</p>
        </div>
    );
}
```

### What's Happening?

1. `value={name}` -- the input shows whatever `name` is (controlled input)
2. `onChange` fires every time the user types a character
3. `event.target.value` is the current text in the input
4. `setName(event.target.value)` updates state with the new text
5. React re-renders, and the `<p>` tags show the updated name

This is called a **controlled input** -- React controls the input's value through state.

---

## 7. State with Arrays

Working with arrays in state requires creating NEW arrays (never mutate!):

```jsx
import { useState } from "react";

function TodoList() {
    const [todos, setTodos] = useState(["Learn React", "Build a project"]);
    const [inputValue, setInputValue] = useState("");

    // ADD an item (create new array with spread)
    const addTodo = () => {
        if (inputValue.trim() === "") return;
        setTodos([...todos, inputValue]);  // New array with old items + new item
        setInputValue("");  // Clear input
    };

    // REMOVE an item (filter creates a new array)
    const removeTodo = (indexToRemove) => {
        setTodos(todos.filter((_, index) => index !== indexToRemove));
    };

    return (
        <div>
            <h2>Todo List ({todos.length} items)</h2>
            
            <input
                value={inputValue}
                onChange={(e) => setInputValue(e.target.value)}
                placeholder="New todo..."
            />
            <button onClick={addTodo}>Add</button>
            
            <ul>
                {todos.map((todo, index) => (
                    <li key={index}>
                        {todo}
                        <button onClick={() => removeTodo(index)}>Delete</button>
                    </li>
                ))}
            </ul>
        </div>
    );
}
```

### Common Array State Operations

```jsx
const [items, setItems] = useState(["a", "b", "c"]);

// ADD to end
setItems([...items, "d"]);

// ADD to beginning
setItems(["z", ...items]);

// REMOVE by index
setItems(items.filter((_, i) => i !== indexToRemove));

// REMOVE by value
setItems(items.filter((item) => item !== "b"));

// UPDATE at index
setItems(items.map((item, i) => i === indexToUpdate ? newValue : item));

// NEVER DO THIS -- don't mutate directly!
// items.push("d");       // BAD!
// items[0] = "z";        // BAD!
// items.splice(1, 1);    // BAD!
```

> **Why no mutation?** React compares the old state reference to the new one. If you mutate the same array, React sees the same reference and thinks nothing changed. Creating a NEW array gives React a new reference, so it knows to re-render.

---

## 8. State with Objects

Similar to arrays -- always create a new object:

```jsx
import { useState } from "react";

function UserProfile() {
    const [user, setUser] = useState({
        name: "Alice",
        email: "alice@example.com",
        age: 30
    });

    // Update ONE property (spread the rest)
    const updateName = (newName) => {
        setUser({ ...user, name: newName });
        // Creates a new object with all old properties, but name is overwritten
    };

    const updateAge = () => {
        setUser({ ...user, age: user.age + 1 });
    };

    return (
        <div>
            <h2>{user.name}</h2>
            <p>Email: {user.email}</p>
            <p>Age: {user.age}</p>
            
            <input
                value={user.name}
                onChange={(e) => updateName(e.target.value)}
            />
            <button onClick={updateAge}>Birthday!</button>
        </div>
    );
}
```

### Common Object State Operations

```jsx
const [user, setUser] = useState({ name: "Alice", age: 30, city: "NYC" });

// UPDATE one property
setUser({ ...user, name: "Bob" });

// UPDATE multiple properties
setUser({ ...user, name: "Bob", age: 25 });

// ADD a new property
setUser({ ...user, email: "bob@example.com" });

// REMOVE a property (using destructuring + rest)
const { city, ...userWithoutCity } = user;
setUser(userWithoutCity);

// NEVER DO THIS:
// user.name = "Bob";  // BAD! Mutation!
// setUser(user);      // BAD! Same reference!
```

---

## 9. Important Rules and Gotchas

### Rule 1: Only Call Hooks at the Top Level

```jsx
// GOOD
function MyComponent() {
    const [count, setCount] = useState(0);  // Top level
    // ...
}

// BAD -- inside a condition
function MyComponent() {
    if (someCondition) {
        const [count, setCount] = useState(0);  // ERROR!
    }
}

// BAD -- inside a loop
function MyComponent() {
    for (let i = 0; i < 5; i++) {
        const [count, setCount] = useState(0);  // ERROR!
    }
}
```

### Rule 2: State Updates Are Asynchronous

```jsx
function Counter() {
    const [count, setCount] = useState(0);

    const handleClick = () => {
        setCount(count + 1);
        console.log(count);  // Still shows OLD value! (0, not 1)
        // The new value is available on the next render
    };
}
```

### Rule 3: Use Functional Updates for Dependent State

When the new state depends on the old state, use a function:

```jsx
// SOMETIMES WRONG (if called rapidly)
setCount(count + 1);

// ALWAYS CORRECT (uses the latest state)
setCount((prevCount) => prevCount + 1);

// Example: incrementing 3 times
const incrementThree = () => {
    // These might not work as expected:
    setCount(count + 1);  // All three use the SAME old count value
    setCount(count + 1);
    setCount(count + 1);
    // Result: count + 1 (not count + 3!)

    // These ALWAYS work:
    setCount((prev) => prev + 1);  // prev is 0, returns 1
    setCount((prev) => prev + 1);  // prev is 1, returns 2
    setCount((prev) => prev + 1);  // prev is 2, returns 3
    // Result: count + 3
};
```

### Rule 4: Multiple State Variables Are Fine

```jsx
function Form() {
    const [name, setName] = useState("");
    const [email, setEmail] = useState("");
    const [age, setAge] = useState(0);
    const [isSubscribed, setIsSubscribed] = useState(false);
    // Having multiple useState calls is perfectly normal!
}
```

---

## 10. Complete Example: Light/Dark Theme Toggle

```jsx
import { useState } from "react";

function ThemeToggle() {
    const [isDark, setIsDark] = useState(false);

    const theme = {
        backgroundColor: isDark ? "#1a1a1a" : "#ffffff",
        color: isDark ? "#ffffff" : "#1a1a1a",
        padding: "40px",
        minHeight: "100vh",
        transition: "all 0.3s ease"
    };

    return (
        <div style={theme}>
            <h1>{isDark ? "Dark" : "Light"} Mode</h1>
            <p>Click the button to switch themes.</p>
            <button onClick={() => setIsDark(!isDark)}>
                Switch to {isDark ? "Light" : "Dark"} Mode
            </button>
        </div>
    );
}

export default ThemeToggle;
```

---

## Key Takeaways

1. **State** is data that changes over time and causes the UI to update
2. **`useState(initialValue)`** returns `[currentValue, setterFunction]`
3. **Calling the setter** triggers a re-render -- React calls your component function again with the new value
4. **Never mutate state directly** -- always create new arrays/objects with spread `...`
5. **Controlled inputs** use `value` + `onChange` to keep React in control
6. Use **functional updates** `setCount(prev => prev + 1)` when new state depends on old state
7. You can have **multiple `useState` calls** in one component -- that's perfectly normal
8. Hooks must be called at the **top level** of your component, not inside conditions or loops

---

## Try It Yourself

1. Build a counter that can increment, decrement, and reset to zero
2. Build a toggle that shows/hides a paragraph of text
3. Build a character counter: an input field that shows "X/280 characters" below it
4. Build a color picker: three range sliders (R, G, B) that preview the resulting color
5. Build a simple todo list: add items, display them, delete items
