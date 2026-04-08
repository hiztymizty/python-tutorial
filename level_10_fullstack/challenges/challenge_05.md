# Level 10 - Challenge 5: Your First React Component

## Task
Create a functional React component that displays a greeting card. This is your introduction to React and JSX.

You can practice this in any of these ways:
- Use the online editor at [https://react.new](https://react.new) (instant setup)
- Create a local project with Vite (covered in Challenge 6)

### Requirements
1. Create a component called `GreetingCard` that accepts a `name` prop.
2. The component should render a card with:
   - A heading that says "Hello, [name]!"
   - A paragraph with today's date (use `new Date().toLocaleDateString()`)
   - A paragraph that says "Welcome to React. This is your first component."
3. Style the card using an inline style object:
   - A border of `"2px solid #4a90d9"`
   - Border radius of `"12px"`
   - Padding of `"24px"`
   - Max width of `"400px"`
   - Background color of `"#f0f7ff"`
4. In your App component, render the `GreetingCard` three times with different names.

## Hints
- A React functional component is just a JavaScript function that returns JSX.
- JSX looks like HTML but lives inside JavaScript. You can embed any JavaScript expression inside `{}`.
- Props are passed like HTML attributes: `<GreetingCard name="Alice" />`.
- Inside the component, access props as the first function parameter: `function GreetingCard({ name })`.
- Inline styles in React use a JavaScript object with camelCase properties: `style={{ backgroundColor: "red" }}` (note the double curly braces: outer = "this is a JS expression", inner = "this is an object").

## Starter Code
```javascript
// GreetingCard.jsx

function GreetingCard({ name }) {
  // TODO: Create a style object for the card

  return (
    // TODO: Return JSX with heading, date, and welcome message
    // TODO: Apply the style object
    <div>
      <p>Replace this with your card content</p>
    </div>
  );
}

// App.jsx

function App() {
  return (
    <div style={{ padding: "40px", fontFamily: "Arial, sans-serif" }}>
      <h1>My Greeting Cards</h1>
      {/* TODO: Render GreetingCard three times with different names */}
    </div>
  );
}

export default App;
```

## Expected Result
The page should show three styled cards, each looking like:

```
┌──────────────────────────────────┐
│  Hello, Alice!                   │
│  Today's date: 4/2/2026          │
│  Welcome to React. This is your  │
│  first component.                │
└──────────────────────────────────┘

┌──────────────────────────────────┐
│  Hello, Bob!                     │
│  Today's date: 4/2/2026          │
│  Welcome to React. This is your  │
│  first component.                │
└──────────────────────────────────┘

┌──────────────────────────────────┐
│  Hello, Charlie!                 │
│  Today's date: 4/2/2026          │
│  Welcome to React. This is your  │
│  first component.                │
└──────────────────────────────────┘
```

---

## Solution
<details>
<summary>Click to reveal solution</summary>

```javascript
// GreetingCard.jsx

function GreetingCard({ name }) {
  const today = new Date().toLocaleDateString();

  const cardStyle = {
    border: "2px solid #4a90d9",
    borderRadius: "12px",
    padding: "24px",
    maxWidth: "400px",
    backgroundColor: "#f0f7ff",
    marginBottom: "16px",
  };

  return (
    <div style={cardStyle}>
      <h2>Hello, {name}!</h2>
      <p>Today's date: {today}</p>
      <p>Welcome to React. This is your first component.</p>
    </div>
  );
}

export default GreetingCard;
```

```javascript
// App.jsx

import GreetingCard from "./GreetingCard";

function App() {
  return (
    <div style={{ padding: "40px", fontFamily: "Arial, sans-serif" }}>
      <h1>My Greeting Cards</h1>
      <GreetingCard name="Alice" />
      <GreetingCard name="Bob" />
      <GreetingCard name="Charlie" />
    </div>
  );
}

export default App;
```

### Explanation
- **`function GreetingCard({ name })`** defines a functional component. The `{ name }` syntax is object destructuring on the props parameter. When we write `<GreetingCard name="Alice" />`, React passes `{ name: "Alice" }` as the props object, and we destructure `name` from it.
- **`const today = new Date().toLocaleDateString()`** creates a human-readable date string. This runs every time the component renders.
- **`const cardStyle = { ... }`** is a regular JavaScript object. In JSX, we pass it to the `style` attribute with `style={cardStyle}`. Note that CSS property names are camelCase (`borderRadius` instead of `border-radius`), and values are strings.
- **`{name}`** and **`{today}`** inside JSX are JavaScript expressions. Anything inside `{}` in JSX gets evaluated as JavaScript and its result is inserted into the output.
- **`<GreetingCard name="Alice" />`** is how we use (render) a component. The self-closing `/>` is required in JSX for elements without children. Each instance of `GreetingCard` is independent with its own props.
- **`export default GreetingCard`** makes the component available for import in other files. `import GreetingCard from "./GreetingCard"` brings it into App.jsx.
- We render the component three times with different `name` props. React creates three separate instances, each displaying its own name. This is the power of components: write once, reuse many times with different data.
</details>
