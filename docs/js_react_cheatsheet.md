# JavaScript & React Cheatsheet for Python Developers

A quick reference for Python developers learning JavaScript and React from scratch.

---

## JavaScript Basics

### Variables

```js
// Use let for values that change
let count = 0;
count = 5;

// Use const for values that don't change (prefer this by default)
const name = "Alice";
const API_URL = "https://api.example.com";

// NEVER use var -- it has confusing scoping rules
```

### Data Types

```js
// String
const greeting = "hello";
const greeting2 = 'hello';   // single or double quotes both work

// Number (no int vs float distinction)
const age = 30;
const price = 9.99;

// Boolean
const isActive = true;

// Null (intentional absence of value -- like Python's None)
const result = null;

// Undefined (variable declared but not assigned)
let something;
console.log(something); // undefined

// Array (like Python list)
const colors = ["red", "green", "blue"];

// Object (like Python dict)
const person = { name: "Alice", age: 30 };
```

### Operators

```js
// Arithmetic
const sum = 10 + 3;       // 13
const diff = 10 - 3;      // 7
const prod = 10 * 3;      // 30
const quot = 10 / 3;      // 3.333...
const rem = 10 % 3;       // 1
const exp = 10 ** 3;      // 1000

// Comparison -- ALWAYS use === and !==
5 === 5        // true  (strict equality, checks type + value)
5 === "5"      // false
5 !== 3        // true
5 > 3          // true
5 >= 5         // true

// AVOID == and != (they do type coercion and cause bugs)
5 == "5"       // true -- this is why you avoid ==

// Logical
true && false  // false  (and)
true || false  // true   (or)
!true          // false  (not)
```

### Template Literals

```js
// Python: f"Hello {name}, you are {age} years old"
// JS:    `Hello ${name}, you are ${age} years old`
const name = "Alice";
const age = 30;
const msg = `Hello ${name}, you are ${age} years old`;
const calc = `2 + 2 = ${2 + 2}`;

// Multiline strings (no triple quotes needed)
const html = `
  <div>
    <p>${msg}</p>
  </div>
`;
```

### Console.log

```js
console.log("Hello");                     // print a value
console.log("Name:", name, "Age:", age);  // print multiple values
console.log({ name, age });              // print as object (handy for debugging)
console.error("Something broke");         // print to stderr
console.warn("Watch out");               // print a warning
```

---

## Functions

### Function Declaration

```js
// Named function (hoisted -- can be called before it's defined)
function greet(name) {
  return `Hello, ${name}!`;
}
greet("Alice"); // "Hello, Alice!"
```

### Arrow Function

```js
// Arrow function (the most common style in React)
const greet = (name) => {
  return `Hello, ${name}!`;
};

// Short form: if the body is a single expression, skip {} and return
const greet = (name) => `Hello, ${name}!`;

// Single parameter: parentheses optional
const double = n => n * 2;
```

### Default Parameters

```js
// Python: def greet(name="World"):
function greet(name = "World") {
  return `Hello, ${name}!`;
}
greet();        // "Hello, World!"
greet("Alice"); // "Hello, Alice!"
```

### Rest Parameters

```js
// Python: def total(*args):
function total(...numbers) {
  return numbers.reduce((sum, n) => sum + n, 0);
}
total(1, 2, 3); // 6

// numbers is a real array, unlike Python's tuple
```

---

## Arrays & Array Methods

### Creating Arrays

```js
const fruits = ["apple", "banana", "cherry"];
const nums = [1, 2, 3, 4, 5];
const empty = [];
const mixed = [1, "two", true, null]; // any types
```

### Mutating Methods

```js
const arr = [1, 2, 3];

arr.push(4);       // [1, 2, 3, 4]      -- add to end
arr.pop();         // [1, 2, 3]          -- remove from end (returns 4)
arr.unshift(0);    // [0, 1, 2, 3]       -- add to start
arr.shift();       // [1, 2, 3]          -- remove from start (returns 0)
arr.splice(1, 1);  // [1, 3]             -- remove 1 item at index 1
```

### Iteration Methods (these return new arrays/values -- they do NOT mutate)

```js
const nums = [1, 2, 3, 4, 5];

// .map() -- transform each element (like list comprehension)
// Python: [n * 2 for n in nums]
const doubled = nums.map(n => n * 2);           // [2, 4, 6, 8, 10]

// .filter() -- keep elements that pass a test
// Python: [n for n in nums if n > 3]
const big = nums.filter(n => n > 3);            // [4, 5]

// .find() -- return first match (or undefined)
const found = nums.find(n => n > 3);            // 4

// .forEach() -- loop without returning (like a for loop)
nums.forEach(n => console.log(n));

// .reduce() -- accumulate into a single value
const sum = nums.reduce((acc, n) => acc + n, 0); // 15
```

### Search & Slice

```js
const fruits = ["apple", "banana", "cherry", "banana"];

fruits.includes("banana");   // true
fruits.indexOf("banana");    // 1 (first occurrence)
fruits.indexOf("grape");     // -1 (not found)

// .slice(start, end) -- extract portion (does NOT mutate)
fruits.slice(1, 3);          // ["banana", "cherry"]
fruits.slice(1);             // ["banana", "cherry", "banana"]
```

### Spread Operator

```js
const arr1 = [1, 2, 3];
const arr2 = [4, 5, 6];

// Combine arrays (like [*list1, *list2] in Python)
const combined = [...arr1, ...arr2];     // [1, 2, 3, 4, 5, 6]

// Copy an array
const copy = [...arr1];

// Add items
const withZero = [0, ...arr1];           // [0, 1, 2, 3]
```

---

## Objects

### Creating Objects

```js
// Python: {"name": "Alice", "age": 30}
// JS:    keys don't need quotes (unless they have special chars)
const person = {
  name: "Alice",
  age: 30,
  isStudent: false,
};
```

### Accessing Properties

```js
// Dot notation (most common)
person.name;       // "Alice"
person.age;        // 30

// Bracket notation (when key is dynamic or has special chars)
person["name"];    // "Alice"
const key = "age";
person[key];       // 30
```

### Destructuring

```js
// Python: name, age = person["name"], person["age"]
// JS:
const { name, age } = person;
console.log(name); // "Alice"
console.log(age);  // 30

// Rename while destructuring
const { name: userName, age: userAge } = person;

// Default values
const { name, role = "user" } = person;

// Works in function parameters too (very common in React)
function greet({ name, age }) {
  return `${name} is ${age}`;
}
greet(person);
```

### Spread Operator for Objects

```js
// Copy an object
const copy = { ...person };

// Merge / override (like {**dict1, **dict2} in Python)
const updated = { ...person, age: 31, role: "admin" };
// { name: "Alice", age: 31, isStudent: false, role: "admin" }
```

### Object Methods

```js
const user = {
  name: "Alice",
  greet() {
    return `Hi, I'm ${this.name}`;
  },
};
user.greet(); // "Hi, I'm Alice"

// Useful static methods
Object.keys(person);    // ["name", "age", "isStudent"]
Object.values(person);  // ["Alice", 30, false]
Object.entries(person); // [["name","Alice"], ["age",30], ["isStudent",false]]
```

---

## Async JavaScript

### Promises (Brief)

```js
// A Promise represents a future value (like an IOU)
// It's either: pending, fulfilled (resolved), or rejected
const promise = fetch("https://api.example.com/data");
// promise is a Promise object, NOT the data itself
```

### async / await

```js
// Python: async def / await
// JS:     async function / await
async function getUser(id) {
  const response = await fetch(`https://api.example.com/users/${id}`);
  const data = await response.json(); // .json() also returns a promise
  return data;
}
```

### fetch() API

```js
// GET request
const response = await fetch("https://api.example.com/users");
const users = await response.json();

// POST request
const response = await fetch("https://api.example.com/users", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ name: "Alice", age: 30 }),
});
const newUser = await response.json();
```

### try / catch

```js
// Python: try / except
// JS:     try / catch
async function getUser(id) {
  try {
    const response = await fetch(`/api/users/${id}`);
    if (!response.ok) {
      throw new Error(`HTTP ${response.status}`);
    }
    return await response.json();
  } catch (error) {
    console.error("Failed to fetch user:", error.message);
  }
}
```

---

## React Essentials

### Function Components

```jsx
// A component is just a function that returns JSX (HTML-like syntax)
function Welcome() {
  return <h1>Hello, World!</h1>;
}

// Arrow function style (equally common)
const Welcome = () => {
  return <h1>Hello, World!</h1>;
};
```

### JSX Rules

```jsx
// 1. Use className instead of class
<div className="container">...</div>

// 2. Must have ONE root element (use <> fragment if needed)
return (
  <>
    <h1>Title</h1>
    <p>Paragraph</p>
  </>
);

// 3. Use {} for JavaScript expressions inside JSX
<p>Hello, {name}!</p>
<p>{2 + 2}</p>
<p>{isLoggedIn ? "Welcome back" : "Please log in"}</p>

// 4. Self-closing tags must end with />
<img src="photo.jpg" />
<input type="text" />
<br />
```

### Props

```jsx
// Props = arguments passed to a component (like function parameters)
function Greeting({ name, age }) {
  return <p>Hello {name}, age {age}</p>;
}

// Using the component
<Greeting name="Alice" age={30} />

// Children prop (content between opening and closing tags)
function Card({ children, title }) {
  return (
    <div className="card">
      <h2>{title}</h2>
      {children}
    </div>
  );
}

<Card title="Info">
  <p>This is the card content.</p>
</Card>
```

### useState Hook

```jsx
import { useState } from "react";

function Counter() {
  // [currentValue, setterFunction] = useState(initialValue)
  const [count, setCount] = useState(0);

  return (
    <div>
      <p>Count: {count}</p>
      <button onClick={() => setCount(count + 1)}>+1</button>
      <button onClick={() => setCount(prev => prev - 1)}>-1</button>
    </div>
  );
}
```

### useEffect Hook

```jsx
import { useState, useEffect } from "react";

function UserProfile({ userId }) {
  const [user, setUser] = useState(null);

  // Runs after render. Dependency array controls WHEN it re-runs.
  useEffect(() => {
    fetch(`/api/users/${userId}`)
      .then(res => res.json())
      .then(data => setUser(data));
  }, [userId]); // re-runs only when userId changes

  // Common dependency array patterns:
  // useEffect(() => {}, []);       -- run once on mount only
  // useEffect(() => {}, [a, b]);   -- run when a or b changes
  // useEffect(() => {});           -- run after every render (rare)

  // Cleanup function (like a destructor)
  useEffect(() => {
    const timer = setInterval(() => console.log("tick"), 1000);
    return () => clearInterval(timer); // cleanup on unmount
  }, []);

  if (!user) return <p>Loading...</p>;
  return <h1>{user.name}</h1>;
}
```

### Event Handling

```jsx
function Form() {
  const [text, setText] = useState("");

  // onClick
  const handleClick = () => {
    alert("Clicked!");
  };

  // onChange (fires on every keystroke)
  const handleChange = (e) => {
    setText(e.target.value);
  };

  // onSubmit
  const handleSubmit = (e) => {
    e.preventDefault(); // prevent page reload (IMPORTANT)
    console.log("Submitted:", text);
  };

  return (
    <form onSubmit={handleSubmit}>
      <input value={text} onChange={handleChange} />
      <button type="button" onClick={handleClick}>Click me</button>
      <button type="submit">Submit</button>
    </form>
  );
}
```

### Conditional Rendering

```jsx
function Dashboard({ isLoggedIn, notifications }) {
  return (
    <div>
      {/* && operator: render right side only if left is true */}
      {isLoggedIn && <p>Welcome back!</p>}

      {/* Ternary: if/else in JSX */}
      {isLoggedIn ? <LogoutButton /> : <LoginButton />}

      {/* Combine with length checks */}
      {notifications.length > 0 && (
        <p>You have {notifications.length} notifications</p>
      )}
    </div>
  );
}
```

### Lists and Keys

```jsx
function TodoList({ todos }) {
  return (
    <ul>
      {todos.map(todo => (
        // key must be unique and stable -- use id, NOT array index
        <li key={todo.id}>
          {todo.text} {todo.done && "(done)"}
        </li>
      ))}
    </ul>
  );
}

// Usage
<TodoList todos={[
  { id: 1, text: "Learn JS", done: true },
  { id: 2, text: "Learn React", done: false },
]} />
```

### Controlled Form Inputs

```jsx
function SignupForm() {
  const [form, setForm] = useState({ name: "", email: "" });

  // One handler for multiple fields
  const handleChange = (e) => {
    setForm(prev => ({
      ...prev,
      [e.target.name]: e.target.value,
    }));
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    console.log(form);
  };

  return (
    <form onSubmit={handleSubmit}>
      <input name="name" value={form.name} onChange={handleChange} />
      <input name="email" value={form.email} onChange={handleChange} />
      <button type="submit">Sign Up</button>
    </form>
  );
}
```

---

## React Router

### Setup and Route Definitions

```jsx
// npm install react-router-dom
import { BrowserRouter, Routes, Route, Link } from "react-router-dom";

function App() {
  return (
    <BrowserRouter>
      <nav>
        <Link to="/">Home</Link>
        <Link to="/about">About</Link>
        <Link to="/users/42">User 42</Link>
      </nav>

      <Routes>
        <Route path="/" element={<Home />} />
        <Route path="/about" element={<About />} />
        <Route path="/users/:id" element={<UserProfile />} />
        <Route path="*" element={<NotFound />} />
      </Routes>
    </BrowserRouter>
  );
}
```

### useParams and useNavigate

```jsx
import { useParams, useNavigate } from "react-router-dom";

function UserProfile() {
  // Get URL parameters (like /users/:id)
  const { id } = useParams();

  // Programmatic navigation
  const navigate = useNavigate();

  const goHome = () => navigate("/");
  const goBack = () => navigate(-1);

  return (
    <div>
      <h1>User {id}</h1>
      <button onClick={goHome}>Go Home</button>
      <button onClick={goBack}>Go Back</button>
    </div>
  );
}
```

---

## Fetching Data in React

### fetch Inside useEffect (Standard Pattern)

```jsx
import { useState, useEffect } from "react";

function UserList() {
  const [users, setUsers] = useState([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    async function fetchUsers() {
      try {
        const res = await fetch("https://api.example.com/users");
        if (!res.ok) throw new Error(`HTTP ${res.status}`);
        const data = await res.json();
        setUsers(data);
      } catch (err) {
        setError(err.message);
      } finally {
        setLoading(false);
      }
    }

    fetchUsers();
  }, []); // empty array = run once on mount

  if (loading) return <p>Loading...</p>;
  if (error) return <p>Error: {error}</p>;

  return (
    <ul>
      {users.map(user => (
        <li key={user.id}>{user.name}</li>
      ))}
    </ul>
  );
}
```

### Loading / Error States

```jsx
// Always track three states when fetching data:
const [data, setData] = useState(null);     // the fetched data
const [loading, setLoading] = useState(true); // is it still loading?
const [error, setError] = useState(null);    // did something go wrong?

// Render accordingly
if (loading) return <Spinner />;
if (error) return <ErrorMessage message={error} />;
return <DataDisplay data={data} />;
```

### axios Alternative

```jsx
// npm install axios
import axios from "axios";

// axios is a popular alternative to fetch:
// - auto-parses JSON (no .json() call needed)
// - auto-throws on HTTP errors (no manual res.ok check)
// - cleaner syntax for POST/PUT/DELETE

useEffect(() => {
  async function fetchUsers() {
    try {
      const { data } = await axios.get("/api/users");
      setUsers(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  fetchUsers();
}, []);

// POST with axios
await axios.post("/api/users", { name: "Alice", age: 30 });
// No need for JSON.stringify or Content-Type header
```

---

## Python to JavaScript Comparison Table

| Python | JavaScript | Notes |
|---|---|---|
| `print("hello")` | `console.log("hello")` | |
| `f"Hello {name}"` | `` `Hello ${name}` `` | Backticks, not quotes |
| `def greet(name):` | `function greet(name) {}` | Or `const greet = (name) => {}` |
| `[1, 2, 3]` (list) | `[1, 2, 3]` (array) | Very similar |
| `{"key": "val"}` (dict) | `{key: "val"}` (object) | JS keys unquoted |
| `for x in items:` | `for (const x of items) {}` | `for...of` for values |
| `for i, x in enumerate(items):` | `items.forEach((x, i) => {})` | Index is second arg |
| `None` | `null` / `undefined` | `null` = intentional, `undefined` = unset |
| `True` / `False` | `true` / `false` | Lowercase in JS |
| `try` / `except` | `try` / `catch` | |
| `raise ValueError("msg")` | `throw new Error("msg")` | |
| `len(arr)` | `arr.length` | Property, not function |
| `"hello" in my_list` | `myList.includes("hello")` | |
| `my_dict.get("key", default)` | `obj.key ?? default` | `??` is nullish coalescing |
| `lambda x: x * 2` | `(x) => x * 2` | Arrow function |
| `[x*2 for x in nums]` | `nums.map(x => x * 2)` | |
| `[x for x in nums if x > 3]` | `nums.filter(x => x > 3)` | |
| `import math` | `import math from "math"` | ES modules (or `require()` in Node) |
| `from math import sqrt` | `import { sqrt } from "math"` | Named imports |
| `# comment` | `// comment` | |
| `snake_case` | `camelCase` | JS convention |
| `class MyClass:` | `class MyClass {}` | Similar but JS uses `constructor()` |
| `self` | `this` | |
| `isinstance(x, str)` | `typeof x === "string"` | |
| `and` / `or` / `not` | `&&` / `\|\|` / `!` | |
