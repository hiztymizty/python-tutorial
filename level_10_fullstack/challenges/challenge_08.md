# Level 10 - Challenge 8: Counter App with useState

## Task
Build a counter application that teaches you React's `useState` hook — the most fundamental way to add interactivity to a React component.

### Requirements
1. Display a count number, starting at 0.
2. Add three buttons: **Increment (+1)**, **Decrement (-1)**, and **Reset (back to 0)**.
3. Display a status message below the count:
   - If count > 0: show "Positive" in green
   - If count < 0: show "Negative" in red
   - If count === 0: show "Zero" in gray
4. **Bonus:** Add a "Step Size" input field. The increment and decrement buttons should change by the step size instead of 1. Default step size is 1.
5. Style everything neatly with a centered layout.

## Hints
- Import useState: `import { useState } from "react";`
- Declare state: `const [count, setCount] = useState(0);` — `count` is the current value, `setCount` is the function to update it.
- Never modify state directly (`count = 5` will NOT work). Always use the setter: `setCount(5)` or `setCount(prev => prev + 1)`.
- For the step size, use `parseInt()` or `Number()` to convert the input string to a number.
- Conditional rendering can be done with ternary operators or `&&`: `{count > 0 && <span>Positive</span>}`.

## Starter Code
```javascript
// Counter.jsx
import { useState } from "react";

function Counter() {
  // TODO: Create state for count (start at 0)
  // TODO: Create state for step size (start at 1)

  // TODO: Create increment, decrement, and reset handler functions

  return (
    <div>
      <h1>Counter</h1>
      {/* TODO: Display the count */}
      {/* TODO: Add increment, decrement, reset buttons */}
      {/* TODO: Display Positive / Negative / Zero */}
      {/* BONUS: Add step size input */}
    </div>
  );
}

export default Counter;
```

```javascript
// App.jsx
import Counter from "./Counter";

function App() {
  return (
    <div style={{ padding: "40px", fontFamily: "Arial, sans-serif" }}>
      <Counter />
    </div>
  );
}

export default App;
```

## Expected Result
The page shows a centered counter that looks something like:

```
        Counter

          0
       [ Zero ]

  [ - ]  [ Reset ]  [ + ]

  Step size: [1]
```

- Clicking **+** increments the count by the step size.
- Clicking **-** decrements the count by the step size.
- Clicking **Reset** sets the count back to 0.
- The status label changes color and text based on the count.
- Changing the step size input to 5 makes the buttons add/subtract 5.

---

## Solution
<details>
<summary>Click to reveal solution</summary>

```javascript
// Counter.jsx
import { useState } from "react";

function Counter() {
  const [count, setCount] = useState(0);
  const [step, setStep] = useState(1);

  const increment = () => setCount((prev) => prev + step);
  const decrement = () => setCount((prev) => prev - step);
  const reset = () => setCount(0);

  const handleStepChange = (e) => {
    const value = parseInt(e.target.value);
    if (!isNaN(value) && value > 0) {
      setStep(value);
    }
  };

  // Determine status text and color
  let statusText = "Zero";
  let statusColor = "#888";
  if (count > 0) {
    statusText = "Positive";
    statusColor = "#27ae60";
  } else if (count < 0) {
    statusText = "Negative";
    statusColor = "#e74c3c";
  }

  const containerStyle = {
    textAlign: "center",
    maxWidth: "400px",
    margin: "0 auto",
    padding: "40px 20px",
    fontFamily: "Arial, sans-serif",
  };

  const countStyle = {
    fontSize: "4rem",
    fontWeight: "bold",
    color: "#2c3e50",
    margin: "16px 0",
  };

  const statusStyle = {
    fontSize: "1.2rem",
    color: statusColor,
    fontWeight: "bold",
    marginBottom: "24px",
  };

  const buttonStyle = {
    padding: "12px 24px",
    fontSize: "1.1rem",
    margin: "0 8px",
    border: "none",
    borderRadius: "8px",
    cursor: "pointer",
    backgroundColor: "#4a90d9",
    color: "white",
  };

  const resetButtonStyle = {
    ...buttonStyle,
    backgroundColor: "#888",
  };

  const stepContainerStyle = {
    marginTop: "24px",
    fontSize: "1rem",
    color: "#555",
  };

  const stepInputStyle = {
    width: "60px",
    padding: "8px",
    fontSize: "1rem",
    textAlign: "center",
    borderRadius: "6px",
    border: "1px solid #ccc",
    marginLeft: "8px",
  };

  return (
    <div style={containerStyle}>
      <h1>Counter</h1>

      <div style={countStyle}>{count}</div>

      <div style={statusStyle}>{statusText}</div>

      <div>
        <button style={buttonStyle} onClick={decrement}>
          -
        </button>
        <button style={resetButtonStyle} onClick={reset}>
          Reset
        </button>
        <button style={buttonStyle} onClick={increment}>
          +
        </button>
      </div>

      <div style={stepContainerStyle}>
        <label>
          Step size:
          <input
            type="number"
            value={step}
            min="1"
            onChange={handleStepChange}
            style={stepInputStyle}
          />
        </label>
      </div>
    </div>
  );
}

export default Counter;
```

```javascript
// App.jsx
import Counter from "./Counter";

function App() {
  return (
    <div>
      <Counter />
    </div>
  );
}

export default App;
```

### Explanation
- **`const [count, setCount] = useState(0)`** declares a state variable called `count` with an initial value of `0`, and a setter function `setCount`. Every time `setCount` is called with a new value, React re-renders the component with the updated count.
- **`const [step, setStep] = useState(1)`** is a second, independent piece of state for the step size. You can have as many `useState` calls as you need in a component.
- **`setCount((prev) => prev + step)`** uses the "functional update" form. Instead of passing a value directly, we pass a function that receives the previous state and returns the new state. This is the safe way to update state based on the previous value, especially when updates might batch together.
- **`const handleStepChange = (e) => { ... }`** handles the input's `onChange` event. `e.target.value` is the current text in the input (always a string). We convert it to a number with `parseInt()` and validate it with `isNaN()` before updating state.
- **Conditional status:** We use simple if/else to determine the status text and color. These variables are recalculated every time the component renders (which happens every time state changes).
- **`onClick={increment}`** is how you attach a click handler in JSX. Note that we pass the function reference (`increment`), not a function call (`increment()`). If you wrote `onClick={increment()}`, the function would run immediately during render, not when clicked.
- **Spread operator in styles:** `{ ...buttonStyle, backgroundColor: "#888" }` copies all properties from `buttonStyle` and overrides just `backgroundColor`. This is a clean way to create style variations.
</details>
