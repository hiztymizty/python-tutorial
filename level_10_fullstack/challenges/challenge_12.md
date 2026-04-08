# Level 10 - Challenge 12: Add Routing to a React App

## Task
Add multiple pages to your React app using React Router. You will create a navigation bar and several pages, including a 404 page for unknown URLs.

### Setup
First, install React Router in your Vite project:
```bash
npm install react-router-dom
```

### Requirements
1. Create 4 page components:
   - **Home** — A welcome page with a heading and short description.
   - **About** — An "About" page with some information about the app.
   - **Contact** — A contact page with a simple (non-functional) contact form.
   - **NotFound** — A 404 page displayed for any unrecognized URL.
2. Set up React Router in your `App.jsx` with these routes:
   - `/` shows the Home page
   - `/about` shows the About page
   - `/contact` shows the Contact page
   - `*` (catch-all) shows the NotFound page
3. Create a navigation bar at the top that uses React Router's `<Link>` component (not `<a>` tags) to navigate between pages without a full page reload.
4. Highlight or style the currently active link using the `<NavLink>` component.

## Hints
- Wrap your app in `<BrowserRouter>` (usually in `main.jsx`).
- Use `<Routes>` and `<Route>` to define your routes.
- Use `<Link to="/about">About</Link>` for navigation (not `<a href>`). `<Link>` navigates without reloading the page.
- `<NavLink>` works like `<Link>` but adds a CSS class when the link is active. Use the `className` callback: `className={({ isActive }) => isActive ? "active" : ""}`.
- The catch-all route `<Route path="*" element={<NotFound />} />` handles any URL that does not match the other routes.
- Put the navigation bar outside of `<Routes>` so it appears on every page.

## Starter Code
```javascript
// main.jsx
import React from "react";
import ReactDOM from "react-dom/client";
import { BrowserRouter } from "react-router-dom";
import App from "./App";
import "./index.css";

ReactDOM.createRoot(document.getElementById("root")).render(
  <React.StrictMode>
    <BrowserRouter>
      <App />
    </BrowserRouter>
  </React.StrictMode>
);
```

```javascript
// App.jsx
import { Routes, Route } from "react-router-dom";
// TODO: Import your page components
// TODO: Import Navbar component

function App() {
  return (
    <div>
      {/* TODO: Navbar (appears on all pages) */}
      {/* TODO: Routes */}
    </div>
  );
}

export default App;
```

```javascript
// pages/Home.jsx
function Home() {
  return (
    <div>
      {/* TODO: Welcome content */}
    </div>
  );
}

export default Home;
```

```javascript
// components/Navbar.jsx
// TODO: Import Link or NavLink from react-router-dom
// TODO: Create a navigation bar with links to each page

function Navbar() {
  return (
    <nav>
      {/* TODO: Navigation links */}
    </nav>
  );
}

export default Navbar;
```

## Expected Result

**Home page (URL: `/`):**
```
[ Home ]  [ About ]  [ Contact ]
─────────────────────────────────
Welcome Home!

This is a multi-page React app using React Router.
Explore the navigation above.
```

**About page (URL: `/about`):**
```
[ Home ]  [ About ]  [ Contact ]
─────────────────────────────────
About This App

This app was built to learn React Router.
React Router lets you create single-page apps
with multiple pages and URL navigation.
```

**Unknown URL (URL: `/anything-else`):**
```
[ Home ]  [ About ]  [ Contact ]
─────────────────────────────────
404 - Page Not Found

The page you are looking for does not exist.

[ Go back to Home ]
```

The currently active page's link should be visually highlighted in the navbar.

---

## Solution
<details>
<summary>Click to reveal solution</summary>

```javascript
// main.jsx
import React from "react";
import ReactDOM from "react-dom/client";
import { BrowserRouter } from "react-router-dom";
import App from "./App";
import "./index.css";

ReactDOM.createRoot(document.getElementById("root")).render(
  <React.StrictMode>
    <BrowserRouter>
      <App />
    </BrowserRouter>
  </React.StrictMode>
);
```

```javascript
// App.jsx
import { Routes, Route } from "react-router-dom";
import Navbar from "./components/Navbar";
import Home from "./pages/Home";
import About from "./pages/About";
import Contact from "./pages/Contact";
import NotFound from "./pages/NotFound";

function App() {
  return (
    <div style={{ fontFamily: "Arial, sans-serif" }}>
      <Navbar />
      <main style={{ maxWidth: "700px", margin: "0 auto", padding: "32px 20px" }}>
        <Routes>
          <Route path="/" element={<Home />} />
          <Route path="/about" element={<About />} />
          <Route path="/contact" element={<Contact />} />
          <Route path="*" element={<NotFound />} />
        </Routes>
      </main>
    </div>
  );
}

export default App;
```

```javascript
// components/Navbar.jsx
import { NavLink } from "react-router-dom";

function Navbar() {
  const navStyle = {
    display: "flex",
    gap: "4px",
    padding: "16px 20px",
    backgroundColor: "#2c3e50",
  };

  const linkStyle = {
    color: "#ccc",
    textDecoration: "none",
    padding: "8px 16px",
    borderRadius: "6px",
    fontSize: "1rem",
  };

  const activeLinkStyle = {
    ...linkStyle,
    color: "#fff",
    backgroundColor: "#4a90d9",
  };

  return (
    <nav style={navStyle}>
      <NavLink
        to="/"
        end
        style={({ isActive }) => (isActive ? activeLinkStyle : linkStyle)}
      >
        Home
      </NavLink>
      <NavLink
        to="/about"
        style={({ isActive }) => (isActive ? activeLinkStyle : linkStyle)}
      >
        About
      </NavLink>
      <NavLink
        to="/contact"
        style={({ isActive }) => (isActive ? activeLinkStyle : linkStyle)}
      >
        Contact
      </NavLink>
    </nav>
  );
}

export default Navbar;
```

```javascript
// pages/Home.jsx

function Home() {
  return (
    <div>
      <h1>Welcome Home!</h1>
      <p style={{ fontSize: "1.1rem", lineHeight: "1.6", color: "#555" }}>
        This is a multi-page React app using React Router. Explore the
        navigation above to visit different pages.
      </p>
      <p style={{ fontSize: "1.1rem", lineHeight: "1.6", color: "#555" }}>
        Try navigating to <code>/about</code> or <code>/contact</code>, or
        type a random URL to see the 404 page.
      </p>
    </div>
  );
}

export default Home;
```

```javascript
// pages/About.jsx

function About() {
  return (
    <div>
      <h1>About This App</h1>
      <p style={{ fontSize: "1.1rem", lineHeight: "1.6", color: "#555" }}>
        This app was built to learn React Router. React Router lets you create
        single-page applications with multiple "pages" and URL-based navigation
        — all without reloading the browser.
      </p>
      <h2>Technologies Used</h2>
      <ul style={{ fontSize: "1.05rem", lineHeight: "1.8", color: "#555" }}>
        <li>React</li>
        <li>React Router</li>
        <li>Vite</li>
        <li>JavaScript (ES6+)</li>
      </ul>
    </div>
  );
}

export default About;
```

```javascript
// pages/Contact.jsx
import { useState } from "react";

function Contact() {
  const [formData, setFormData] = useState({ name: "", message: "" });
  const [submitted, setSubmitted] = useState(false);

  const handleSubmit = (e) => {
    e.preventDefault();
    setSubmitted(true);
    setFormData({ name: "", message: "" });
  };

  const inputStyle = {
    width: "100%",
    padding: "10px",
    fontSize: "1rem",
    border: "1px solid #ccc",
    borderRadius: "6px",
    boxSizing: "border-box",
    marginBottom: "12px",
  };

  return (
    <div>
      <h1>Contact Us</h1>

      {submitted && (
        <p style={{ color: "#27ae60", fontWeight: "bold" }}>
          Thank you for your message!
        </p>
      )}

      <form onSubmit={handleSubmit} style={{ maxWidth: "400px" }}>
        <label style={{ display: "block", marginBottom: "4px", fontWeight: "bold" }}>
          Name
        </label>
        <input
          type="text"
          value={formData.name}
          onChange={(e) => setFormData({ ...formData, name: e.target.value })}
          placeholder="Your name"
          required
          style={inputStyle}
        />

        <label style={{ display: "block", marginBottom: "4px", fontWeight: "bold" }}>
          Message
        </label>
        <textarea
          value={formData.message}
          onChange={(e) =>
            setFormData({ ...formData, message: e.target.value })
          }
          placeholder="Your message"
          required
          rows={4}
          style={inputStyle}
        />

        <button
          type="submit"
          style={{
            padding: "10px 24px",
            fontSize: "1rem",
            backgroundColor: "#4a90d9",
            color: "white",
            border: "none",
            borderRadius: "6px",
            cursor: "pointer",
          }}
        >
          Send Message
        </button>
      </form>
    </div>
  );
}

export default Contact;
```

```javascript
// pages/NotFound.jsx
import { Link } from "react-router-dom";

function NotFound() {
  return (
    <div style={{ textAlign: "center", padding: "40px 0" }}>
      <h1 style={{ fontSize: "3rem", color: "#e74c3c" }}>404</h1>
      <h2>Page Not Found</h2>
      <p style={{ color: "#888", marginBottom: "24px" }}>
        The page you are looking for does not exist.
      </p>
      <Link
        to="/"
        style={{
          display: "inline-block",
          padding: "10px 24px",
          backgroundColor: "#4a90d9",
          color: "white",
          textDecoration: "none",
          borderRadius: "8px",
        }}
      >
        Go back to Home
      </Link>
    </div>
  );
}

export default NotFound;
```

### Explanation
- **`<BrowserRouter>`** wraps the entire app in `main.jsx`. This enables React Router to listen for URL changes and render the appropriate page. It must be an ancestor of any component that uses routing features.
- **`<Routes>` and `<Route>`** define which component to render for each URL path. React Router checks each `<Route>` in order and renders the first one that matches. The `path="*"` route is a catch-all that matches anything not caught by the other routes.
- **`<Route path="/" element={<Home />} />`** means "when the URL is exactly `/`, render the `Home` component." The `element` prop takes a JSX element (not just a component reference).
- **`<Navbar />` is outside `<Routes>`** so it renders on every page. Only the content inside `<Routes>` changes when the URL changes. This is how you create a persistent layout (navbar, footer, sidebar, etc.).
- **`<NavLink>` vs `<Link>`**: Both prevent full page reloads (unlike `<a>` tags). `<NavLink>` adds extra functionality: it provides an `isActive` boolean that you can use to style the currently active link differently. The `end` prop on the Home link means it should only be active when the URL is exactly `/`, not when it starts with `/` (which would match all URLs).
- **`style={({ isActive }) => ...}`** is NavLink's style callback. It receives an object with `isActive` and lets you return different style objects based on whether the link matches the current URL.
- **`<Link to="/">Go back to Home</Link>`** in the NotFound page navigates back to the home page. Using `<Link>` instead of `<a>` keeps it a client-side navigation (no page reload).
- **File organization:** Pages go in a `pages/` folder, reusable components in `components/`. This is a common convention in React projects, though not required by React itself.
</details>
