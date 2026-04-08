# Level 10 - Lesson 10: Events and Forms in React

> **Real-life analogy:** Imagine you're filling out a form at a doctor's office. As you write your name, the receptionist's computer screen updates in real-time to show what you're writing. That's a controlled input -- React watches every keystroke and keeps its own record of what you've typed. When you click "Submit," React handles the form data instead of sending it to a server the old-fashioned way.

## What You'll Learn
- Handling click events in React
- How events work differently in React vs. vanilla JS
- Form submission handling
- Controlled inputs (React's way of managing forms)
- Handling multiple form fields
- Basic form validation

---

## 1. Handling Click Events

In vanilla JavaScript, you use `addEventListener`. In React, you pass event handlers as props.

### Vanilla JS vs React

```javascript
// Vanilla JS
document.querySelector("button").addEventListener("click", () => {
    console.log("Clicked!");
});
```

```jsx
// React -- much cleaner!
function App() {
    const handleClick = () => {
        console.log("Clicked!");
    };

    return <button onClick={handleClick}>Click Me</button>;
}
```

### Key Differences from HTML/Vanilla JS

| HTML/Vanilla JS | React |
|----------------|-------|
| `onclick="handleClick()"` | `onClick={handleClick}` |
| lowercase: `onclick` | camelCase: `onClick` |
| String: `"handleClick()"` | Reference: `{handleClick}` |
| Uses `addEventListener` | Pass function as prop |

### Common Mistake: Calling vs. Passing a Function

```jsx
// WRONG -- this calls the function immediately on render!
<button onClick={handleClick()}>Click</button>

// RIGHT -- this passes the function to be called later
<button onClick={handleClick}>Click</button>

// RIGHT -- if you need to pass arguments, wrap in arrow function
<button onClick={() => handleClick("hello")}>Click</button>
```

### Event Handler with the Event Object

```jsx
function App() {
    const handleClick = (event) => {
        console.log("Button text:", event.target.textContent);
        console.log("Mouse position:", event.clientX, event.clientY);
    };

    return <button onClick={handleClick}>Click Me</button>;
}
```

### Common Events in React

| Event | When It Fires |
|-------|--------------|
| `onClick` | Element is clicked |
| `onDoubleClick` | Element is double-clicked |
| `onChange` | Input/select/textarea value changes |
| `onSubmit` | Form is submitted |
| `onMouseEnter` | Mouse enters element |
| `onMouseLeave` | Mouse leaves element |
| `onKeyDown` | Key is pressed |
| `onKeyUp` | Key is released |
| `onFocus` | Element gains focus |
| `onBlur` | Element loses focus |

---

## 2. Form Submission

In regular HTML, submitting a form refreshes the page. In React, we prevent that and handle the data ourselves.

### Basic Form Handling

```jsx
import { useState } from "react";

function SimpleForm() {
    const [name, setName] = useState("");

    const handleSubmit = (event) => {
        event.preventDefault();  // Prevent page refresh!
        console.log("Submitted name:", name);
        alert(`Hello, ${name}!`);
    };

    return (
        <form onSubmit={handleSubmit}>
            <label htmlFor="name">Name:</label>
            <input
                id="name"
                type="text"
                value={name}
                onChange={(e) => setName(e.target.value)}
            />
            <button type="submit">Submit</button>
        </form>
    );
}
```

### What's Happening Step by Step

1. User types in the input -- `onChange` fires for each keystroke
2. `setName(e.target.value)` updates state with the current input text
3. React re-renders, showing the updated `value`
4. User clicks "Submit" -- `onSubmit` fires on the form
5. `event.preventDefault()` stops the browser from refreshing
6. We use the `name` state value to do whatever we want

---

## 3. Controlled Inputs -- React's Way

A **controlled input** is an input whose value is controlled by React state. The state is the "single source of truth."

### Text Input
```jsx
const [text, setText] = useState("");

<input
    type="text"
    value={text}
    onChange={(e) => setText(e.target.value)}
/>
```

### Number Input
```jsx
const [age, setAge] = useState(0);

<input
    type="number"
    value={age}
    onChange={(e) => setAge(Number(e.target.value))}
/>
```

Note: `e.target.value` is always a string, even for number inputs. Use `Number()` to convert.

### Textarea
```jsx
const [bio, setBio] = useState("");

<textarea
    value={bio}
    onChange={(e) => setBio(e.target.value)}
    rows={4}
/>
```

### Select (Dropdown)
```jsx
const [color, setColor] = useState("red");

<select value={color} onChange={(e) => setColor(e.target.value)}>
    <option value="red">Red</option>
    <option value="green">Green</option>
    <option value="blue">Blue</option>
</select>
```

### Checkbox
```jsx
const [isChecked, setIsChecked] = useState(false);

<label>
    <input
        type="checkbox"
        checked={isChecked}
        onChange={(e) => setIsChecked(e.target.checked)}
    />
    I agree to the terms
</label>
```

Note: Checkboxes use `checked` instead of `value`, and `e.target.checked` instead of `e.target.value`.

### Radio Buttons
```jsx
const [size, setSize] = useState("medium");

<div>
    <label>
        <input
            type="radio"
            name="size"
            value="small"
            checked={size === "small"}
            onChange={(e) => setSize(e.target.value)}
        />
        Small
    </label>
    <label>
        <input
            type="radio"
            name="size"
            value="medium"
            checked={size === "medium"}
            onChange={(e) => setSize(e.target.value)}
        />
        Medium
    </label>
    <label>
        <input
            type="radio"
            name="size"
            value="large"
            checked={size === "large"}
            onChange={(e) => setSize(e.target.value)}
        />
        Large
    </label>
</div>
```

---

## 4. Multiple Form Fields

For forms with many fields, you can use a single state object instead of many separate `useState` calls.

### Approach 1: Separate State (Simple Forms)

```jsx
function SimpleForm() {
    const [name, setName] = useState("");
    const [email, setEmail] = useState("");

    // Works fine for 2-3 fields
}
```

### Approach 2: Object State (Complex Forms)

```jsx
import { useState } from "react";

function RegistrationForm() {
    const [formData, setFormData] = useState({
        firstName: "",
        lastName: "",
        email: "",
        password: "",
        age: "",
        newsletter: false
    });

    // One handler for ALL text inputs!
    const handleChange = (event) => {
        const { name, value, type, checked } = event.target;
        
        setFormData({
            ...formData,
            [name]: type === "checkbox" ? checked : value
            //  ^^ Computed property name -- uses the input's "name" attribute as the key
        });
    };

    const handleSubmit = (event) => {
        event.preventDefault();
        console.log("Form submitted:", formData);
        // Send to API, etc.
    };

    return (
        <form onSubmit={handleSubmit}>
            <input
                name="firstName"
                type="text"
                value={formData.firstName}
                onChange={handleChange}
                placeholder="First Name"
            />
            
            <input
                name="lastName"
                type="text"
                value={formData.lastName}
                onChange={handleChange}
                placeholder="Last Name"
            />
            
            <input
                name="email"
                type="email"
                value={formData.email}
                onChange={handleChange}
                placeholder="Email"
            />
            
            <input
                name="password"
                type="password"
                value={formData.password}
                onChange={handleChange}
                placeholder="Password"
            />
            
            <input
                name="age"
                type="number"
                value={formData.age}
                onChange={handleChange}
                placeholder="Age"
            />
            
            <label>
                <input
                    name="newsletter"
                    type="checkbox"
                    checked={formData.newsletter}
                    onChange={handleChange}
                />
                Subscribe to newsletter
            </label>
            
            <button type="submit">Register</button>
        </form>
    );
}
```

### How the Magic `handleChange` Works

```jsx
const handleChange = (event) => {
    const { name, value, type, checked } = event.target;
    // For <input name="email" value="a@b.com" />:
    //   name = "email"
    //   value = "a@b.com"
    //   type = "email"
    //   checked = undefined (not a checkbox)
    
    setFormData({
        ...formData,                                   // Keep all existing fields
        [name]: type === "checkbox" ? checked : value  // Update the one that changed
    });
    // [name] is a "computed property name" -- it uses the VARIABLE name as the key
    // So if name = "email", this becomes: { ...formData, email: "a@b.com" }
};
```

> **Python analogy:** This is like using `**kwargs` and dictionary unpacking:
> ```python
> form_data = {**form_data, name: value}
> # or
> form_data[name] = value
> ```

---

## 5. Form Validation

### Basic Validation on Submit

```jsx
import { useState } from "react";

function LoginForm() {
    const [formData, setFormData] = useState({
        email: "",
        password: ""
    });
    const [errors, setErrors] = useState({});

    const handleChange = (e) => {
        const { name, value } = e.target;
        setFormData({ ...formData, [name]: value });
        
        // Clear error when user starts typing
        if (errors[name]) {
            setErrors({ ...errors, [name]: "" });
        }
    };

    const validate = () => {
        const newErrors = {};
        
        // Email validation
        if (!formData.email) {
            newErrors.email = "Email is required";
        } else if (!formData.email.includes("@")) {
            newErrors.email = "Please enter a valid email";
        }
        
        // Password validation
        if (!formData.password) {
            newErrors.password = "Password is required";
        } else if (formData.password.length < 6) {
            newErrors.password = "Password must be at least 6 characters";
        }
        
        return newErrors;
    };

    const handleSubmit = (e) => {
        e.preventDefault();
        
        const validationErrors = validate();
        
        if (Object.keys(validationErrors).length > 0) {
            setErrors(validationErrors);
            return;  // Don't submit if there are errors
        }
        
        // Form is valid! Submit it
        console.log("Submitting:", formData);
        alert("Login successful!");
    };

    return (
        <form onSubmit={handleSubmit}>
            <div>
                <label htmlFor="email">Email:</label>
                <input
                    id="email"
                    name="email"
                    type="email"
                    value={formData.email}
                    onChange={handleChange}
                />
                {errors.email && (
                    <span style={{ color: "red" }}>{errors.email}</span>
                )}
            </div>
            
            <div>
                <label htmlFor="password">Password:</label>
                <input
                    id="password"
                    name="password"
                    type="password"
                    value={formData.password}
                    onChange={handleChange}
                />
                {errors.password && (
                    <span style={{ color: "red" }}>{errors.password}</span>
                )}
            </div>
            
            <button type="submit">Log In</button>
        </form>
    );
}

export default LoginForm;
```

### Real-Time Validation (On Change)

```jsx
const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData({ ...formData, [name]: value });

    // Validate as user types
    if (name === "email" && value && !value.includes("@")) {
        setErrors({ ...errors, email: "Must contain @" });
    } else if (name === "password" && value && value.length < 6) {
        setErrors({ ...errors, password: `Need ${6 - value.length} more characters` });
    } else {
        setErrors({ ...errors, [name]: "" });
    }
};
```

---

## 6. Complete Example: Contact Form

```jsx
import { useState } from "react";

function ContactForm() {
    const [formData, setFormData] = useState({
        name: "",
        email: "",
        subject: "general",
        message: "",
        urgent: false
    });
    const [errors, setErrors] = useState({});
    const [submitted, setSubmitted] = useState(false);

    const handleChange = (e) => {
        const { name, value, type, checked } = e.target;
        setFormData({
            ...formData,
            [name]: type === "checkbox" ? checked : value
        });
    };

    const validate = () => {
        const newErrors = {};
        if (!formData.name.trim()) newErrors.name = "Name is required";
        if (!formData.email.trim()) newErrors.email = "Email is required";
        if (!formData.email.includes("@")) newErrors.email = "Invalid email";
        if (!formData.message.trim()) newErrors.message = "Message is required";
        if (formData.message.length < 10) newErrors.message = "Message too short (min 10 chars)";
        return newErrors;
    };

    const handleSubmit = (e) => {
        e.preventDefault();
        const validationErrors = validate();

        if (Object.keys(validationErrors).length > 0) {
            setErrors(validationErrors);
            return;
        }

        // In a real app, you'd send this to your API
        console.log("Sending message:", formData);
        setSubmitted(true);
    };

    if (submitted) {
        return (
            <div style={{ textAlign: "center", padding: "40px" }}>
                <h2>Thank you, {formData.name}!</h2>
                <p>We'll respond to {formData.email} soon.</p>
                <button onClick={() => {
                    setFormData({ name: "", email: "", subject: "general", message: "", urgent: false });
                    setSubmitted(false);
                    setErrors({});
                }}>
                    Send Another Message
                </button>
            </div>
        );
    }

    return (
        <form onSubmit={handleSubmit} style={{ maxWidth: "400px" }}>
            <h2>Contact Us</h2>

            <div style={{ marginBottom: "12px" }}>
                <label>Name:</label><br />
                <input
                    name="name"
                    value={formData.name}
                    onChange={handleChange}
                    style={{ width: "100%", padding: "8px" }}
                />
                {errors.name && <p style={{ color: "red", margin: "4px 0" }}>{errors.name}</p>}
            </div>

            <div style={{ marginBottom: "12px" }}>
                <label>Email:</label><br />
                <input
                    name="email"
                    type="email"
                    value={formData.email}
                    onChange={handleChange}
                    style={{ width: "100%", padding: "8px" }}
                />
                {errors.email && <p style={{ color: "red", margin: "4px 0" }}>{errors.email}</p>}
            </div>

            <div style={{ marginBottom: "12px" }}>
                <label>Subject:</label><br />
                <select
                    name="subject"
                    value={formData.subject}
                    onChange={handleChange}
                    style={{ width: "100%", padding: "8px" }}
                >
                    <option value="general">General Inquiry</option>
                    <option value="support">Technical Support</option>
                    <option value="billing">Billing</option>
                    <option value="feedback">Feedback</option>
                </select>
            </div>

            <div style={{ marginBottom: "12px" }}>
                <label>Message:</label><br />
                <textarea
                    name="message"
                    value={formData.message}
                    onChange={handleChange}
                    rows={5}
                    style={{ width: "100%", padding: "8px" }}
                />
                {errors.message && <p style={{ color: "red", margin: "4px 0" }}>{errors.message}</p>}
                <small>{formData.message.length}/500 characters</small>
            </div>

            <div style={{ marginBottom: "12px" }}>
                <label>
                    <input
                        name="urgent"
                        type="checkbox"
                        checked={formData.urgent}
                        onChange={handleChange}
                    />
                    {" "}Mark as urgent
                </label>
            </div>

            <button type="submit" style={{ padding: "10px 24px" }}>
                Send Message
            </button>
        </form>
    );
}

export default ContactForm;
```

---

## Key Takeaways

1. **Events in React** use camelCase (`onClick`, `onChange`, `onSubmit`) and take function references, not strings
2. **Always use `event.preventDefault()`** in form `onSubmit` to prevent page refresh
3. **Controlled inputs** use `value` + `onChange` -- React state is the single source of truth
4. **For checkboxes**, use `checked` and `e.target.checked` instead of `value` and `e.target.value`
5. **One `handleChange` function** can handle many inputs if each has a `name` attribute matching the state key
6. **Form validation** can be done on submit, on change, or both
7. **Never call a function** in an event handler: `onClick={handleClick}` not `onClick={handleClick()}`
8. **Pass arguments** with an arrow function: `onClick={() => deleteItem(id)}`

---

## Try It Yourself

1. Create a button that toggles between "ON" and "OFF" text when clicked
2. Build a form with name, email, and message fields that logs the data on submit
3. Add validation: all fields required, email must contain "@", message must be > 20 characters
4. Build a "character counter" textarea that shows remaining characters (max 280, like Twitter)
5. Build a color picker form: three number inputs for R, G, B (0-255) that preview the color in a div
