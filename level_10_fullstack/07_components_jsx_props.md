# Level 10 - Lesson 7: Components, JSX, and Props

> **Real-life analogy:** Think of a business card. It has a standard layout (name, title, phone, email) but each person's card has different information. In React, a component is the business card template, and props are the specific information you fill in for each person. One template, unlimited cards.

## What You'll Learn
- What components are and how to create them
- JSX -- the HTML-like syntax inside JavaScript
- JSX rules (the gotchas that trip up beginners)
- Props -- passing data to components
- Composing components together
- Many practical code examples

---

## 1. What Is a Component?

A **component** is a JavaScript function that returns JSX (HTML-like code). It's a reusable piece of your UI.

### Your First Component

```jsx
// A component is just a function that returns JSX
function Greeting() {
    return <h1>Hello, World!</h1>;
}
```

That's it! A function that returns some HTML-like code. Three rules:
1. **The function name must start with a capital letter** (`Greeting`, not `greeting`)
2. **It must return JSX** (or `null` if you want to render nothing)
3. **It must return ONE root element** (more on this below)

### Using a Component

```jsx
// In App.jsx
function App() {
    return (
        <div>
            <Greeting />
            <Greeting />
            <Greeting />
        </div>
    );
}
```

This renders three copies of `Greeting`. Reusability!

### Python Analogy

```python
# Python: A function that returns a formatted string
def greeting():
    return "Hello, World!"

# Use it multiple times
print(greeting())
print(greeting())
print(greeting())
```

The difference: React components return UI elements, not just strings.

---

## 2. JSX -- HTML-Like Syntax in JavaScript

JSX (JavaScript XML) lets you write HTML-like code inside JavaScript. It looks like HTML, but it's actually JavaScript that gets converted into `React.createElement()` calls behind the scenes.

### JSX Looks Like HTML

```jsx
function UserCard() {
    return (
        <div className="card">
            <h2>Alice Smith</h2>
            <p>Software Developer</p>
            <img src="avatar.jpg" alt="Alice's photo" />
        </div>
    );
}
```

### But It's NOT HTML -- Key Differences

#### Rule 1: Use `className` Instead of `class`

`class` is a reserved keyword in JavaScript, so JSX uses `className`:

```jsx
// HTML
<div class="container">...</div>

// JSX (React)
<div className="container">...</div>
```

#### Rule 2: Use `htmlFor` Instead of `for`

```jsx
// HTML
<label for="email">Email</label>

// JSX (React)
<label htmlFor="email">Email</label>
```

#### Rule 3: All Tags Must Be Closed

```jsx
// HTML (self-closing tags are optional)
<img src="pic.jpg">
<br>
<input type="text">

// JSX (self-closing tags are REQUIRED)
<img src="pic.jpg" />
<br />
<input type="text" />
```

#### Rule 4: One Root Element

A component must return ONE element at the top level:

```jsx
// BAD -- two root elements
function Bad() {
    return (
        <h1>Title</h1>
        <p>Paragraph</p>
    );
}

// GOOD -- wrapped in a div
function Good() {
    return (
        <div>
            <h1>Title</h1>
            <p>Paragraph</p>
        </div>
    );
}

// GOOD -- using a Fragment (empty tags) to avoid extra div
function AlsoGood() {
    return (
        <>
            <h1>Title</h1>
            <p>Paragraph</p>
        </>
    );
}
```

**Fragments** (`<>...</>`) group elements without adding an extra HTML element to the page. Use them when you don't want an unnecessary wrapper div.

#### Rule 5: JavaScript Expressions Go in `{}`

Curly braces are the "escape hatch" from HTML into JavaScript:

```jsx
function UserInfo() {
    const name = "Alice";
    const age = 30;
    const isAdmin = true;

    return (
        <div>
            {/* This is a JSX comment */}
            <h1>Hello, {name}!</h1>
            <p>Age: {age}</p>
            <p>Next year: {age + 1}</p>
            <p>Role: {isAdmin ? "Admin" : "User"}</p>
            <p>Uppercase: {name.toUpperCase()}</p>
        </div>
    );
}
```

What you CAN put in `{}`:
- Variables: `{name}`
- Math: `{price * quantity}`
- Function calls: `{name.toUpperCase()}`
- Ternary operator: `{condition ? "yes" : "no"}`
- Array methods: `{items.map(...)}`

What you CANNOT put in `{}`:
- `if`/`else` statements (use ternary instead)
- `for` loops (use `.map()` instead)
- Objects directly (you'll get an error)

#### Rule 6: Inline Styles Use Objects

```jsx
// HTML
<div style="background-color: blue; font-size: 20px;">...</div>

// JSX -- style takes an OBJECT with camelCase properties
<div style={{ backgroundColor: "blue", fontSize: "20px" }}>...</div>
```

The double curly braces: outer `{}` = "here comes JavaScript", inner `{}` = "this is an object".

---

## 3. Props -- Passing Data to Components

**Props** (short for "properties") are how you pass data from a parent component to a child component. They're like function parameters.

### Without Props (Hardcoded)
```jsx
function Greeting() {
    return <h1>Hello, Alice!</h1>;
}

// What if we want to greet Bob? We'd need a whole new component... terrible!
```

### With Props (Flexible)
```jsx
// The component receives props as a parameter
function Greeting(props) {
    return <h1>Hello, {props.name}!</h1>;
}

// Usage -- pass data as attributes
function App() {
    return (
        <div>
            <Greeting name="Alice" />
            <Greeting name="Bob" />
            <Greeting name="Charlie" />
        </div>
    );
}

// Renders:
// Hello, Alice!
// Hello, Bob!
// Hello, Charlie!
```

### Destructuring Props (The Standard Way)

Instead of writing `props.name`, `props.age`, etc., destructure them:

```jsx
// With destructuring (cleaner -- this is the standard way)
function Greeting({ name }) {
    return <h1>Hello, {name}!</h1>;
}

// Multiple props
function UserCard({ name, age, email }) {
    return (
        <div className="card">
            <h2>{name}</h2>
            <p>Age: {age}</p>
            <p>Email: {email}</p>
        </div>
    );
}

// Usage
<UserCard name="Alice" age={30} email="alice@example.com" />
```

### Python Analogy

```python
# Python: function with parameters
def user_card(name, age, email):
    return f"""
    <div class="card">
        <h2>{name}</h2>
        <p>Age: {age}</p>
        <p>Email: {email}</p>
    </div>
    """

# Using it with different data
print(user_card("Alice", 30, "alice@example.com"))
print(user_card("Bob", 25, "bob@example.com"))
```

### Props Can Be Anything

```jsx
// String
<Greeting name="Alice" />

// Number (use curly braces for non-strings!)
<UserCard age={30} />

// Boolean
<Button disabled={true} />
<Button disabled />  {/* shorthand for disabled={true} */}

// Array
<TodoList items={["Buy milk", "Walk dog", "Code"]} />

// Object
<Profile user={{ name: "Alice", age: 30 }} />

// Function (yes, you can pass functions!)
<Button onClick={() => alert("Clicked!")} />
```

### Default Props

```jsx
function Greeting({ name = "stranger" }) {
    return <h1>Hello, {name}!</h1>;
}

<Greeting />           // Hello, stranger!
<Greeting name="Bob" /> // Hello, Bob!
```

### The `children` Prop

A special prop that contains whatever you put BETWEEN the opening and closing tags:

```jsx
function Card({ children }) {
    return (
        <div className="card" style={{ border: "1px solid #ddd", padding: "16px" }}>
            {children}
        </div>
    );
}

// Usage -- anything between <Card> and </Card> becomes "children"
function App() {
    return (
        <div>
            <Card>
                <h2>Title</h2>
                <p>Some content here</p>
            </Card>
            
            <Card>
                <img src="photo.jpg" alt="A photo" />
                <p>A different card</p>
            </Card>
        </div>
    );
}
```

> **Analogy:** `children` is like a picture frame. The frame (Card) stays the same, but you can put any picture inside it.

---

## 4. Composing Components -- Building Complex UIs

Real apps are built by nesting components inside each other:

```jsx
// Small, focused components
function Avatar({ src, alt }) {
    return <img src={src} alt={alt} className="avatar" />;
}

function UserName({ name }) {
    return <span className="username">{name}</span>;
}

function UserBio({ bio }) {
    return <p className="bio">{bio}</p>;
}

// Composed into a larger component
function UserProfile({ user }) {
    return (
        <div className="profile">
            <Avatar src={user.avatar} alt={user.name} />
            <UserName name={user.name} />
            <UserBio bio={user.bio} />
        </div>
    );
}

// Used in the app with data
function App() {
    const users = [
        { id: 1, name: "Alice", avatar: "alice.jpg", bio: "Loves coding" },
        { id: 2, name: "Bob", avatar: "bob.jpg", bio: "Enjoys hiking" },
    ];

    return (
        <div>
            <h1>Our Team</h1>
            {users.map((user) => (
                <UserProfile key={user.id} user={user} />
            ))}
        </div>
    );
}
```

### The `key` Prop

When you render a list with `.map()`, each item needs a unique `key`:

```jsx
// REQUIRED: key helps React track which items changed
const fruits = ["Apple", "Banana", "Cherry"];

return (
    <ul>
        {fruits.map((fruit, index) => (
            <li key={fruit}>{fruit}</li>
        ))}
    </ul>
);
```

Rules for `key`:
- Must be unique among siblings
- Use an `id` from your data if available
- Use the array index as last resort (`key={index}`) -- works but can cause issues with reordering
- Never use random values like `key={Math.random()}` -- breaks React's tracking

---

## 5. Component File Organization

In real projects, each component gets its own file:

```
src/
├── components/
│   ├── Avatar.jsx
│   ├── UserName.jsx
│   ├── UserBio.jsx
│   ├── UserProfile.jsx
│   └── Navbar.jsx
├── App.jsx
└── main.jsx
```

### Exporting and Importing

```jsx
// src/components/Greeting.jsx
function Greeting({ name }) {
    return <h1>Hello, {name}!</h1>;
}

export default Greeting;  // Default export -- one per file

// src/App.jsx
import Greeting from "./components/Greeting";  // Import the component

function App() {
    return <Greeting name="Alice" />;
}

export default App;
```

### Named Exports (Multiple Components Per File)

```jsx
// src/components/Buttons.jsx
export function PrimaryButton({ children, onClick }) {
    return <button className="btn-primary" onClick={onClick}>{children}</button>;
}

export function SecondaryButton({ children, onClick }) {
    return <button className="btn-secondary" onClick={onClick}>{children}</button>;
}

// src/App.jsx
import { PrimaryButton, SecondaryButton } from "./components/Buttons";
```

> **Python analogy:**
> - `export default` is like having one main class in a Python module
> - `import X from "./file"` is like `from file import X`
> - Named exports are like `from file import ClassA, ClassB`

---

## 6. Putting It All Together -- A Product Card Example

```jsx
// src/components/ProductCard.jsx
function ProductCard({ name, price, image, inStock, onAddToCart }) {
    return (
        <div className="product-card">
            <img src={image} alt={name} />
            <h3>{name}</h3>
            <p className="price">${price.toFixed(2)}</p>
            <p className={inStock ? "in-stock" : "out-of-stock"}>
                {inStock ? "In Stock" : "Out of Stock"}
            </p>
            <button 
                onClick={onAddToCart} 
                disabled={!inStock}
            >
                {inStock ? "Add to Cart" : "Unavailable"}
            </button>
        </div>
    );
}

export default ProductCard;

// src/App.jsx
import ProductCard from "./components/ProductCard";

function App() {
    const products = [
        { id: 1, name: "Laptop", price: 999.99, image: "laptop.jpg", inStock: true },
        { id: 2, name: "Phone", price: 699.99, image: "phone.jpg", inStock: true },
        { id: 3, name: "Tablet", price: 499.99, image: "tablet.jpg", inStock: false },
    ];

    const handleAddToCart = (productName) => {
        alert(`Added ${productName} to cart!`);
    };

    return (
        <div>
            <h1>Our Products</h1>
            <div className="product-grid">
                {products.map((product) => (
                    <ProductCard
                        key={product.id}
                        name={product.name}
                        price={product.price}
                        image={product.image}
                        inStock={product.inStock}
                        onAddToCart={() => handleAddToCart(product.name)}
                    />
                ))}
            </div>
        </div>
    );
}

export default App;
```

---

## Quick Reference: JSX Rules

| HTML | JSX |
|------|-----|
| `class="..."` | `className="..."` |
| `for="..."` | `htmlFor="..."` |
| `<img>` | `<img />` |
| `<br>` | `<br />` |
| `style="color: red"` | `style={{ color: "red" }}` |
| `onclick="..."` | `onClick={...}` |
| `<!-- comment -->` | `{/* comment */}` |

---

## Key Takeaways

1. **Components** are functions that return JSX -- they must start with a capital letter
2. **JSX** looks like HTML but has different rules: `className`, self-closing tags, `{}` for JavaScript
3. **Props** pass data from parent to child -- like function parameters
4. **Destructure props** for cleaner code: `function Card({ title, text })` instead of `function Card(props)`
5. **`children`** is a special prop for content between opening and closing tags
6. Always use a unique **`key`** prop when rendering lists with `.map()`
7. **One component per file** is the standard -- export with `export default`
8. Components compose together like LEGO blocks to build complex UIs

---

## Try It Yourself

1. Create a `Greeting` component that takes a `name` prop and displays "Hello, [name]!"
2. Create a `UserCard` component with props for `name`, `email`, and `avatar` (image URL)
3. Render a list of 3 `UserCard` components with different data using `.map()`
4. Create a `Card` component that uses the `children` prop as a wrapper
5. Create a `Badge` component that shows different colors based on a `status` prop ("success", "warning", "error")
