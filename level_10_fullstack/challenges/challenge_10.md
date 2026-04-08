# Level 10 - Challenge 10: Form with Controlled Inputs

## Task
Build a registration form in React where every input is "controlled" — meaning React state is the single source of truth for each input's value. Add basic validation and display the submitted data.

### Requirements
1. Create a `RegistrationForm` component with three fields:
   - **Name** (text input)
   - **Email** (text input)
   - **Password** (password input)
2. All inputs must be controlled: each input's `value` comes from state, and each input's `onChange` updates state.
3. Add validation that runs when the user clicks "Submit":
   - Name must not be empty
   - Email must contain `@` and `.` (simple check)
   - Password must be at least 6 characters
4. Display validation errors next to or below each field (in red).
5. If validation passes, display the submitted data (name and email, but NOT the password) in a success message below the form.
6. After successful submission, clear the form.

## Hints
- A "controlled input" has both `value={stateVariable}` and `onChange={(e) => setStateVariable(e.target.value)}`.
- You can store all form data in one state object: `const [formData, setFormData] = useState({ name: "", email: "", password: "" })`.
- To update one field in a state object: `setFormData({ ...formData, name: e.target.value })` or use a generic handler with `e.target.name`.
- Store errors in a separate state object: `const [errors, setErrors] = useState({})`.
- `e.preventDefault()` in the form's `onSubmit` handler prevents the page from reloading.

## Starter Code
```javascript
// RegistrationForm.jsx
import { useState } from "react";

function RegistrationForm() {
  // TODO: Create state for form data
  // TODO: Create state for errors
  // TODO: Create state for submitted data (to display success message)

  // TODO: Create a handleChange function
  // TODO: Create a validate function
  // TODO: Create a handleSubmit function

  return (
    <form>
      <h2>Register</h2>

      {/* TODO: Name input with error display */}
      {/* TODO: Email input with error display */}
      {/* TODO: Password input with error display */}
      {/* TODO: Submit button */}

      {/* TODO: Success message after submission */}
    </form>
  );
}

export default RegistrationForm;
```

## Expected Result

**Before submission:**
```
Register

Name:     [________________]
Email:    [________________]
Password: [________________]

        [ Register ]
```

**With validation errors (clicking submit with bad data):**
```
Register

Name:     [________________]
          Name is required.

Email:    [not-an-email____]
          Please enter a valid email.

Password: [ab_____________]
          Password must be at least 6 characters.

        [ Register ]
```

**After successful submission:**
```
Register

Name:     [________________]
Email:    [________________]
Password: [________________]

        [ Register ]

  ✓ Registration successful!
    Name: Alice Johnson
    Email: alice@example.com
```

---

## Solution
<details>
<summary>Click to reveal solution</summary>

```javascript
// RegistrationForm.jsx
import { useState } from "react";

function RegistrationForm() {
  const [formData, setFormData] = useState({
    name: "",
    email: "",
    password: "",
  });

  const [errors, setErrors] = useState({});
  const [submitted, setSubmitted] = useState(null);

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData((prev) => ({
      ...prev,
      [name]: value,
    }));

    // Clear the error for this field as the user types
    if (errors[name]) {
      setErrors((prev) => ({
        ...prev,
        [name]: "",
      }));
    }
  };

  const validate = () => {
    const newErrors = {};

    if (!formData.name.trim()) {
      newErrors.name = "Name is required.";
    }

    if (!formData.email.includes("@") || !formData.email.includes(".")) {
      newErrors.email = "Please enter a valid email.";
    }

    if (formData.password.length < 6) {
      newErrors.password = "Password must be at least 6 characters.";
    }

    return newErrors;
  };

  const handleSubmit = (e) => {
    e.preventDefault();

    const newErrors = validate();

    if (Object.keys(newErrors).length > 0) {
      setErrors(newErrors);
      setSubmitted(null);
      return;
    }

    // Validation passed
    setErrors({});
    setSubmitted({ name: formData.name, email: formData.email });
    setFormData({ name: "", email: "", password: "" });
  };

  const containerStyle = {
    maxWidth: "450px",
    margin: "0 auto",
    padding: "32px",
    fontFamily: "Arial, sans-serif",
  };

  const formGroupStyle = {
    marginBottom: "16px",
  };

  const labelStyle = {
    display: "block",
    marginBottom: "4px",
    fontWeight: "bold",
    color: "#2c3e50",
    fontSize: "0.95rem",
  };

  const inputStyle = {
    width: "100%",
    padding: "10px 12px",
    fontSize: "1rem",
    border: "1px solid #ccc",
    borderRadius: "6px",
    boxSizing: "border-box",
  };

  const errorInputStyle = {
    ...inputStyle,
    borderColor: "#e74c3c",
  };

  const errorTextStyle = {
    color: "#e74c3c",
    fontSize: "0.85rem",
    marginTop: "4px",
  };

  const buttonStyle = {
    padding: "12px 32px",
    fontSize: "1rem",
    backgroundColor: "#4a90d9",
    color: "white",
    border: "none",
    borderRadius: "8px",
    cursor: "pointer",
    width: "100%",
  };

  const successStyle = {
    marginTop: "20px",
    padding: "16px",
    backgroundColor: "#eafaf1",
    border: "1px solid #27ae60",
    borderRadius: "8px",
    color: "#27ae60",
  };

  return (
    <div style={containerStyle}>
      <form onSubmit={handleSubmit}>
        <h2>Register</h2>

        <div style={formGroupStyle}>
          <label style={labelStyle} htmlFor="name">
            Name
          </label>
          <input
            id="name"
            name="name"
            type="text"
            value={formData.name}
            onChange={handleChange}
            placeholder="Enter your name"
            style={errors.name ? errorInputStyle : inputStyle}
          />
          {errors.name && <p style={errorTextStyle}>{errors.name}</p>}
        </div>

        <div style={formGroupStyle}>
          <label style={labelStyle} htmlFor="email">
            Email
          </label>
          <input
            id="email"
            name="email"
            type="text"
            value={formData.email}
            onChange={handleChange}
            placeholder="Enter your email"
            style={errors.email ? errorInputStyle : inputStyle}
          />
          {errors.email && <p style={errorTextStyle}>{errors.email}</p>}
        </div>

        <div style={formGroupStyle}>
          <label style={labelStyle} htmlFor="password">
            Password
          </label>
          <input
            id="password"
            name="password"
            type="password"
            value={formData.password}
            onChange={handleChange}
            placeholder="At least 6 characters"
            style={errors.password ? errorInputStyle : inputStyle}
          />
          {errors.password && <p style={errorTextStyle}>{errors.password}</p>}
        </div>

        <button type="submit" style={buttonStyle}>
          Register
        </button>
      </form>

      {submitted && (
        <div style={successStyle}>
          <p>
            <strong>Registration successful!</strong>
          </p>
          <p>Name: {submitted.name}</p>
          <p>Email: {submitted.email}</p>
        </div>
      )}
    </div>
  );
}

export default RegistrationForm;
```

```javascript
// App.jsx
import RegistrationForm from "./RegistrationForm";

function App() {
  return (
    <div>
      <RegistrationForm />
    </div>
  );
}

export default App;
```

### Explanation
- **Controlled inputs:** Each input has a `value` prop tied to state and an `onChange` handler that updates state. This means React always knows the current value of every input. The input cannot change unless state changes.
- **`handleChange` is generic:** Instead of writing a separate handler for each field, we use `e.target.name` (the HTML `name` attribute) and computed property syntax `[name]: value` to update the right field in the state object. This pattern scales to any number of inputs.
- **`[name]: value`** is computed property syntax. If `name` is `"email"`, then `{ [name]: value }` creates `{ email: value }`. Combined with the spread operator, `{ ...prev, [name]: value }` copies all previous fields and updates just the one that changed.
- **Validation in a separate function:** `validate()` returns an errors object. If the object is empty (no keys), there are no errors. We check `Object.keys(newErrors).length > 0` to decide whether to stop submission.
- **`e.preventDefault()`** is critical. Without it, the browser submits the form via a page navigation (the default HTML behavior), which reloads the page and loses all your React state.
- **Error clearing on type:** As the user types, we clear the error for that specific field. This gives immediate feedback that the user is fixing the issue without running the full validation again.
- **`htmlFor`** is the JSX equivalent of HTML's `for` attribute on labels (because `for` is a reserved word in JavaScript). It connects the label to the input for accessibility.
- **Conditional rendering with `&&`:** `{errors.name && <p>...</p>}` renders the error paragraph only if `errors.name` is truthy (a non-empty string). If it is falsy (`""`, `undefined`, or `null`), nothing is rendered.
- **Not displaying the password:** The success message shows the name and email but deliberately omits the password. Never display passwords in the UI after submission.
</details>
