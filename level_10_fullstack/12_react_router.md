# Level 10 - Lesson 12: React Router -- Multi-Page Apps

> **Real-life analogy:** Imagine a building with different rooms (pages). The hallway signs (URLs) tell you which room to go to: `/lobby` takes you to the lobby, `/office/42` takes you to office number 42. React Router is the building's navigation system -- it looks at the URL and shows you the right room (component), without actually leaving the building (no page refresh).

## What You'll Learn
- What routing is and why single-page apps need it
- Installing and setting up React Router
- Creating routes that map URLs to components
- Navigation with `<Link>` (no page refresh)
- URL parameters for dynamic pages
- Building a complete multi-page app

---

## 1. What Is Routing?

**Routing** means: different URLs show different content.

- `yoursite.com/` -- Home page
- `yoursite.com/about` -- About page
- `yoursite.com/users` -- Users list
- `yoursite.com/users/42` -- User #42's profile

In a traditional website, each URL loads a completely new HTML page from the server. In a React **Single-Page App (SPA)**, there's only ONE HTML page. React Router intercepts URL changes and swaps components in and out -- making it feel like different pages, but it's actually super fast because no full page load happens.

### Python Comparison

```python
# FastAPI routing -- different URLs → different functions
@app.get("/")
def home():
    return {"page": "home"}

@app.get("/about")
def about():
    return {"page": "about"}

@app.get("/users/{user_id}")
def get_user(user_id: int):
    return {"user_id": user_id}
```

```jsx
// React Router -- different URLs → different components
<Route path="/" element={<Home />} />
<Route path="/about" element={<About />} />
<Route path="/users/:userId" element={<UserProfile />} />
```

Very similar concept! The syntax just looks different.

---

## 2. Installation

```bash
npm install react-router-dom
```

This adds React Router to your project. It's the standard routing library for React -- used by almost every React app.

---

## 3. Basic Setup

### Step 1: Wrap Your App in BrowserRouter

```jsx
// src/main.jsx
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

`<BrowserRouter>` enables routing for your entire app. It must wrap everything.

### Step 2: Define Routes in App

```jsx
// src/App.jsx
import { Routes, Route } from "react-router-dom";
import Home from "./pages/Home";
import About from "./pages/About";
import Contact from "./pages/Contact";

function App() {
    return (
        <div>
            <h1>My Website</h1>
            
            <Routes>
                <Route path="/" element={<Home />} />
                <Route path="/about" element={<About />} />
                <Route path="/contact" element={<Contact />} />
            </Routes>
        </div>
    );
}

export default App;
```

### Step 3: Create Page Components

```jsx
// src/pages/Home.jsx
function Home() {
    return (
        <div>
            <h2>Home Page</h2>
            <p>Welcome to our website!</p>
        </div>
    );
}
export default Home;

// src/pages/About.jsx
function About() {
    return (
        <div>
            <h2>About Us</h2>
            <p>We are a team of developers.</p>
        </div>
    );
}
export default About;

// src/pages/Contact.jsx
function Contact() {
    return (
        <div>
            <h2>Contact</h2>
            <p>Email us at hello@example.com</p>
        </div>
    );
}
export default Contact;
```

---

## 4. Navigation with `<Link>`

**Never use `<a href>` for internal navigation in React!** It causes a full page reload, which defeats the purpose of a SPA.

Use `<Link>` from React Router instead:

```jsx
import { Link } from "react-router-dom";

function Navbar() {
    return (
        <nav>
            <Link to="/">Home</Link>
            <Link to="/about">About</Link>
            <Link to="/contact">Contact</Link>
        </nav>
    );
}
```

### Link vs. Anchor Tag

```html
<!-- Regular HTML anchor -- causes full page reload (BAD in React) -->
<a href="/about">About</a>

<!-- React Router Link -- no page reload, instant navigation (GOOD) -->
<Link to="/about">About</Link>
```

### NavLink -- Active Link Styling

`<NavLink>` is like `<Link>` but automatically adds an "active" class to the current page's link:

```jsx
import { NavLink } from "react-router-dom";

function Navbar() {
    return (
        <nav>
            <NavLink 
                to="/" 
                className={({ isActive }) => isActive ? "active" : ""}
            >
                Home
            </NavLink>
            <NavLink 
                to="/about"
                className={({ isActive }) => isActive ? "active" : ""}
            >
                About
            </NavLink>
        </nav>
    );
}
```

```css
/* CSS */
.active {
    font-weight: bold;
    color: blue;
    border-bottom: 2px solid blue;
}
```

---

## 5. URL Parameters -- Dynamic Routes

URL parameters let you create dynamic pages like `/users/1`, `/users/2`, `/users/42`:

### Defining a Route with Parameters

```jsx
// The :userId part is a parameter -- it matches any value
<Route path="/users/:userId" element={<UserProfile />} />
```

### Reading Parameters with `useParams`

```jsx
import { useParams } from "react-router-dom";

function UserProfile() {
    const { userId } = useParams();
    // If URL is /users/42, then userId = "42"

    return <h2>Viewing user #{userId}</h2>;
}
```

### Full Example: User List and Detail

```jsx
// src/App.jsx
import { Routes, Route, Link } from "react-router-dom";

function App() {
    return (
        <div>
            <nav>
                <Link to="/">Home</Link> | <Link to="/users">Users</Link>
            </nav>
            
            <Routes>
                <Route path="/" element={<Home />} />
                <Route path="/users" element={<UserList />} />
                <Route path="/users/:userId" element={<UserDetail />} />
            </Routes>
        </div>
    );
}

// Home page
function Home() {
    return <h1>Welcome!</h1>;
}

// List of users with links to their profiles
function UserList() {
    const users = [
        { id: 1, name: "Alice" },
        { id: 2, name: "Bob" },
        { id: 3, name: "Charlie" },
    ];

    return (
        <div>
            <h2>Users</h2>
            <ul>
                {users.map((user) => (
                    <li key={user.id}>
                        <Link to={`/users/${user.id}`}>{user.name}</Link>
                    </li>
                ))}
            </ul>
        </div>
    );
}

// Individual user profile
import { useParams } from "react-router-dom";
import { useState, useEffect } from "react";

function UserDetail() {
    const { userId } = useParams();
    const [user, setUser] = useState(null);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        fetch(`https://jsonplaceholder.typicode.com/users/${userId}`)
            .then((res) => res.json())
            .then((data) => {
                setUser(data);
                setLoading(false);
            });
    }, [userId]);

    if (loading) return <p>Loading...</p>;

    return (
        <div>
            <h2>{user.name}</h2>
            <p>Email: {user.email}</p>
            <p>Phone: {user.phone}</p>
            <Link to="/users">Back to Users</Link>
        </div>
    );
}
```

---

## 6. Programmatic Navigation with `useNavigate`

Sometimes you need to navigate in code (after a form submit, after login, etc.):

```jsx
import { useNavigate } from "react-router-dom";

function LoginForm() {
    const navigate = useNavigate();

    const handleSubmit = (event) => {
        event.preventDefault();
        // ... validate login ...
        
        // Navigate to dashboard after successful login
        navigate("/dashboard");
        
        // Or go back
        // navigate(-1);  // Go back one page (like browser back button)
    };

    return (
        <form onSubmit={handleSubmit}>
            <input type="email" placeholder="Email" />
            <input type="password" placeholder="Password" />
            <button type="submit">Log In</button>
        </form>
    );
}
```

---

## 7. 404 Page (Catch-All Route)

Handle URLs that don't match any route:

```jsx
function App() {
    return (
        <Routes>
            <Route path="/" element={<Home />} />
            <Route path="/about" element={<About />} />
            <Route path="/users/:userId" element={<UserProfile />} />
            
            {/* This catches everything else */}
            <Route path="*" element={<NotFound />} />
        </Routes>
    );
}

function NotFound() {
    return (
        <div>
            <h1>404 - Page Not Found</h1>
            <p>The page you're looking for doesn't exist.</p>
            <Link to="/">Go Home</Link>
        </div>
    );
}
```

---

## 8. Layout with Shared Navbar

Most apps have a navbar that stays on all pages. Use a layout pattern:

```jsx
import { Routes, Route, Link, Outlet } from "react-router-dom";

// Layout component -- wraps all pages
function Layout() {
    return (
        <div>
            <nav style={{ background: "#333", padding: "16px" }}>
                <Link to="/" style={{ color: "white", marginRight: "16px" }}>Home</Link>
                <Link to="/about" style={{ color: "white", marginRight: "16px" }}>About</Link>
                <Link to="/contact" style={{ color: "white" }}>Contact</Link>
            </nav>
            
            <main style={{ padding: "20px" }}>
                <Outlet />  {/* This is where the page content goes */}
            </main>
            
            <footer style={{ background: "#eee", padding: "16px", textAlign: "center" }}>
                <p>My Website 2024</p>
            </footer>
        </div>
    );
}

function App() {
    return (
        <Routes>
            <Route path="/" element={<Layout />}>
                <Route index element={<Home />} />
                <Route path="about" element={<About />} />
                <Route path="contact" element={<Contact />} />
                <Route path="*" element={<NotFound />} />
            </Route>
        </Routes>
    );
}
```

`<Outlet />` is a placeholder -- React Router fills it with whatever page component matches the current URL.

> **Python analogy:** This is like Jinja2 template inheritance in Flask:
> ```html
> <!-- base.html (Layout) -->
> <nav>...</nav>
> {% block content %}{% endblock %}  <!-- This is like <Outlet /> -->
> <footer>...</footer>
> ```

---

## 9. Complete Multi-Page App Example

```
Project structure:
src/
├── components/
│   └── Navbar.jsx
├── pages/
│   ├── Home.jsx
│   ├── About.jsx
│   ├── Users.jsx
│   ├── UserDetail.jsx
│   └── NotFound.jsx
├── App.jsx
└── main.jsx
```

```jsx
// src/components/Navbar.jsx
import { NavLink } from "react-router-dom";

function Navbar() {
    const linkStyle = ({ isActive }) => ({
        color: isActive ? "#61dafb" : "white",
        textDecoration: "none",
        marginRight: "20px",
        fontWeight: isActive ? "bold" : "normal",
    });

    return (
        <nav style={{ background: "#282c34", padding: "16px" }}>
            <NavLink to="/" style={linkStyle}>Home</NavLink>
            <NavLink to="/about" style={linkStyle}>About</NavLink>
            <NavLink to="/users" style={linkStyle}>Users</NavLink>
        </nav>
    );
}

export default Navbar;

// src/App.jsx
import { Routes, Route } from "react-router-dom";
import Navbar from "./components/Navbar";
import Home from "./pages/Home";
import About from "./pages/About";
import Users from "./pages/Users";
import UserDetail from "./pages/UserDetail";
import NotFound from "./pages/NotFound";

function App() {
    return (
        <div>
            <Navbar />
            <main style={{ padding: "20px", maxWidth: "800px", margin: "0 auto" }}>
                <Routes>
                    <Route path="/" element={<Home />} />
                    <Route path="/about" element={<About />} />
                    <Route path="/users" element={<Users />} />
                    <Route path="/users/:userId" element={<UserDetail />} />
                    <Route path="*" element={<NotFound />} />
                </Routes>
            </main>
        </div>
    );
}

export default App;
```

---

## Quick Reference

| What | Code |
|------|------|
| Install | `npm install react-router-dom` |
| Wrap app | `<BrowserRouter><App /></BrowserRouter>` |
| Define routes | `<Routes><Route path="/about" element={<About />} /></Routes>` |
| Link (no reload) | `<Link to="/about">About</Link>` |
| Active link | `<NavLink to="/about" className={({isActive}) => ...}>` |
| URL parameter | `<Route path="/users/:id" ... />` + `useParams()` |
| Navigate in code | `const navigate = useNavigate(); navigate("/home");` |
| 404 page | `<Route path="*" element={<NotFound />} />` |
| Nested layout | `<Route element={<Layout />}><Route index .../></Route>` + `<Outlet />` |

---

## Key Takeaways

1. **React Router** maps URLs to components -- different URLs show different "pages"
2. **`<BrowserRouter>`** wraps your app to enable routing
3. **`<Routes>` and `<Route>`** define which component shows at which URL
4. **`<Link to="/path">`** navigates without page reload (never use `<a href>` for internal links)
5. **`useParams()`** reads URL parameters like `:userId` from the URL
6. **`useNavigate()`** lets you navigate programmatically (e.g., after form submit)
7. **`path="*"`** catches all unmatched URLs for a 404 page
8. **`<Outlet />`** renders child routes inside a layout component

---

## Try It Yourself

1. Create a React app with three pages: Home, About, and Contact, each with a shared navbar
2. Add a Users page that lists 5 users with links to individual user profiles
3. Create a dynamic `/users/:id` page that shows user details based on the URL
4. Add a 404 page that shows for any unmatched URL
5. Use `NavLink` to highlight the currently active page in the navbar
