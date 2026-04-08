# Level 10 - Challenge 13: Connect React to FastAPI

## Task
Build a full-stack mini application: a React frontend that sends form data to a FastAPI backend. This is the capstone of Level 10, bringing together everything you have learned.

### Overview
- **Backend (Python):** A FastAPI server with a POST endpoint that receives registration data and returns a response.
- **Frontend (React):** A form that collects user data and sends it to the backend using `fetch`.
- **CORS:** Configure the backend to accept requests from the React dev server.

### Part 1: Create the FastAPI Backend
1. Create a new folder for the backend (e.g., `backend/`).
2. Install FastAPI and uvicorn if you haven't: `pip install fastapi uvicorn`.
3. Create a `main.py` with:
   - A POST endpoint `/api/register` that accepts JSON with `name`, `email`, and `password`.
   - The endpoint validates that no field is empty and that the email contains `@`.
   - If valid, it returns a success message with the user's name.
   - If invalid, it returns an appropriate error message.
4. Add CORS middleware so the React dev server (port 5173) can make requests.
5. Run with: `uvicorn main:app --reload`

### Part 2: Create the React Frontend
1. In your React project, create a `RegisterForm` component.
2. The form should have inputs for name, email, and password.
3. On submit, POST the data as JSON to `http://localhost:8000/api/register`.
4. Display the server's response below the form:
   - On success: show a green success message.
   - On error: show a red error message.
5. Show a "Submitting..." state while the request is in progress.

### Part 3: Test It
1. Start the FastAPI backend (`uvicorn main:app --reload`).
2. Start the React frontend (`npm run dev`).
3. Fill in the form and submit. Verify that the data travels from React to FastAPI and the response comes back.

## Hints
- FastAPI uses Pydantic models to validate request bodies. Define a model with the fields you expect.
- To add CORS in FastAPI: use `from fastapi.middleware.cors import CORSMiddleware` and `app.add_middleware(...)`.
- In the React `fetch`, set the `Content-Type` header to `"application/json"` and use `JSON.stringify()` for the body.
- The backend runs on port 8000 by default; the React dev server runs on port 5173. These are different origins, so CORS is required.
- Use `response.ok` to check if the backend returned a success status, and `response.json()` to parse the response body.

## Starter Code

**Backend (Python):**
```python
# backend/main.py
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

# TODO: Add CORS middleware

# TODO: Create a Pydantic model for registration data

# TODO: Create a POST endpoint /api/register
```

**Frontend (React):**
```javascript
// src/RegisterForm.jsx
import { useState } from "react";

function RegisterForm() {
  // TODO: State for form fields, response message, and loading

  // TODO: handleSubmit function that POSTs to FastAPI

  return (
    <div>
      <h2>Register (Full-Stack)</h2>
      <form>
        {/* TODO: Name, email, password inputs */}
        {/* TODO: Submit button with loading state */}
      </form>
      {/* TODO: Display server response */}
    </div>
  );
}

export default RegisterForm;
```

## Expected Result

**1. Start both servers in separate terminals:**
```
Terminal 1: uvicorn main:app --reload
Terminal 2: npm run dev
```

**2. Open the React app and fill the form:**
```
Register (Full-Stack)

Name:     [ Alice Johnson      ]
Email:    [ alice@example.com   ]
Password: [ ********            ]

        [ Register ]
```

**3. After clicking Register (success):**
```
  Registration successful!
  Welcome, Alice Johnson! Your account has been created.
```

**4. After clicking Register (with invalid email):**
```
  Error: Please provide a valid email address.
```

**5. FastAPI terminal shows the request:**
```
INFO:     127.0.0.1:54321 - "POST /api/register HTTP/1.1" 200 OK
```

---

## Solution
<details>
<summary>Click to reveal solution</summary>

```python
# backend/main.py
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI()

# --- CORS Setup ---
# This allows the React dev server to make requests to FastAPI.
# Without this, the browser blocks the request because the frontend
# (port 5173) and backend (port 8000) are different origins.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # React dev server
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# --- Pydantic Model ---
class RegistrationData(BaseModel):
    name: str
    email: str
    password: str


# --- Endpoint ---
@app.post("/api/register")
async def register(data: RegistrationData):
    # Validate name
    if not data.name.strip():
        raise HTTPException(status_code=400, detail="Name is required.")

    # Validate email
    if "@" not in data.email or "." not in data.email:
        raise HTTPException(
            status_code=400, detail="Please provide a valid email address."
        )

    # Validate password
    if len(data.password) < 6:
        raise HTTPException(
            status_code=400,
            detail="Password must be at least 6 characters.",
        )

    # In a real app, you would save to a database here.
    # Never store passwords in plain text! Use hashing (e.g., bcrypt).
    return {
        "success": True,
        "message": f"Welcome, {data.name}! Your account has been created.",
    }
```

```javascript
// src/RegisterForm.jsx
import { useState } from "react";

function RegisterForm() {
  const [formData, setFormData] = useState({
    name: "",
    email: "",
    password: "",
  });
  const [response, setResponse] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleChange = (e) => {
    const { name, value } = e.target;
    setFormData((prev) => ({ ...prev, [name]: value }));
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setLoading(true);
    setResponse(null);

    try {
      const res = await fetch("http://localhost:8000/api/register", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify(formData),
      });

      const data = await res.json();

      if (res.ok) {
        setResponse({ type: "success", message: data.message });
        setFormData({ name: "", email: "", password: "" });
      } else {
        // FastAPI returns error details in data.detail
        setResponse({
          type: "error",
          message: data.detail || "Something went wrong.",
        });
      }
    } catch (err) {
      setResponse({
        type: "error",
        message: "Could not connect to server. Is the backend running?",
      });
    } finally {
      setLoading(false);
    }
  };

  const containerStyle = {
    maxWidth: "450px",
    margin: "0 auto",
    padding: "32px",
    fontFamily: "Arial, sans-serif",
  };

  const inputStyle = {
    width: "100%",
    padding: "10px 12px",
    fontSize: "1rem",
    border: "1px solid #ccc",
    borderRadius: "6px",
    boxSizing: "border-box",
    marginBottom: "16px",
  };

  const labelStyle = {
    display: "block",
    marginBottom: "4px",
    fontWeight: "bold",
    color: "#2c3e50",
  };

  const buttonStyle = {
    width: "100%",
    padding: "12px",
    fontSize: "1rem",
    backgroundColor: loading ? "#95a5a6" : "#4a90d9",
    color: "white",
    border: "none",
    borderRadius: "8px",
    cursor: loading ? "not-allowed" : "pointer",
  };

  const successStyle = {
    marginTop: "20px",
    padding: "16px",
    backgroundColor: "#eafaf1",
    border: "1px solid #27ae60",
    borderRadius: "8px",
    color: "#27ae60",
  };

  const errorStyle = {
    marginTop: "20px",
    padding: "16px",
    backgroundColor: "#fdeaea",
    border: "1px solid #e74c3c",
    borderRadius: "8px",
    color: "#e74c3c",
  };

  return (
    <div style={containerStyle}>
      <h2>Register (Full-Stack)</h2>
      <p style={{ color: "#888", marginBottom: "20px" }}>
        This form sends data to a FastAPI backend.
      </p>

      <form onSubmit={handleSubmit}>
        <div>
          <label style={labelStyle} htmlFor="name">
            Name
          </label>
          <input
            id="name"
            name="name"
            type="text"
            value={formData.name}
            onChange={handleChange}
            placeholder="Your full name"
            style={inputStyle}
          />
        </div>

        <div>
          <label style={labelStyle} htmlFor="email">
            Email
          </label>
          <input
            id="email"
            name="email"
            type="text"
            value={formData.email}
            onChange={handleChange}
            placeholder="you@example.com"
            style={inputStyle}
          />
        </div>

        <div>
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
            style={inputStyle}
          />
        </div>

        <button type="submit" disabled={loading} style={buttonStyle}>
          {loading ? "Submitting..." : "Register"}
        </button>
      </form>

      {response && (
        <div style={response.type === "success" ? successStyle : errorStyle}>
          <strong>
            {response.type === "success"
              ? "Registration successful!"
              : "Error"}
          </strong>
          <p style={{ margin: "4px 0 0 0" }}>{response.message}</p>
        </div>
      )}
    </div>
  );
}

export default RegisterForm;
```

```javascript
// src/App.jsx
import RegisterForm from "./RegisterForm";

function App() {
  return (
    <div>
      <RegisterForm />
    </div>
  );
}

export default App;
```

### Explanation

**Backend (FastAPI):**
- **`CORSMiddleware`** is essential for full-stack development. Browsers enforce the Same-Origin Policy: a page on `localhost:5173` cannot make requests to `localhost:8000` by default. CORS (Cross-Origin Resource Sharing) is a mechanism where the backend explicitly says "I allow requests from this origin." We set `allow_origins=["http://localhost:5173"]` to permit only the React dev server.
- **`class RegistrationData(BaseModel)`** is a Pydantic model. FastAPI uses it to automatically parse the JSON request body and validate that all required fields are present. If the JSON does not match the model, FastAPI returns a 422 error automatically.
- **`@app.post("/api/register")`** defines a POST endpoint. The `data: RegistrationData` parameter tells FastAPI to parse the request body as a `RegistrationData` object.
- **`HTTPException(status_code=400, detail="...")`** returns a 400 Bad Request response with a custom error message. The `detail` field is automatically serialized as JSON.
- **Security note:** In a real application, you would hash the password using a library like `bcrypt` or `passlib` before storing it. Never store plain-text passwords.

**Frontend (React):**
- **`fetch("http://localhost:8000/api/register", { method: "POST", ... })`** sends an HTTP POST request to the FastAPI backend. We must specify the full URL including the port because the backend is on a different port than the frontend.
- **`headers: { "Content-Type": "application/json" }`** tells the server that the request body is JSON. Without this header, FastAPI would not know how to parse the body.
- **`body: JSON.stringify(formData)`** converts the JavaScript object to a JSON string. The fetch API requires the body to be a string, not an object.
- **`res.ok`** is `true` for status codes 200-299 and `false` for 400+. We use it to determine whether to show a success or error message.
- **`data.detail`** is where FastAPI puts error messages when you raise an `HTTPException`. For successful responses, we read `data.message` (our custom field).
- **`catch (err)`** handles network errors, such as the backend not running. This is different from HTTP errors (like 400): a 400 response still comes back successfully from the network's perspective.
- **`disabled={loading}`** prevents the user from clicking the submit button multiple times while a request is in flight. We also change the button text and style to indicate the loading state.

**The full-stack flow:**
1. User fills in the form in React.
2. React sends a POST request with JSON data to FastAPI.
3. FastAPI validates the data using the Pydantic model.
4. If valid, FastAPI returns a success JSON response.
5. If invalid, FastAPI returns a 400 error with a detail message.
6. React reads the response and displays the appropriate message.
</details>
