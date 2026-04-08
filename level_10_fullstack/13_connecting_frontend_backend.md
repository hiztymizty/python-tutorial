# Level 10 - Lesson 13: Connecting Frontend to Backend

> **Real-life analogy:** Imagine a restaurant. The **frontend** (React) is the dining room -- where customers see the menu, place orders, and get their food. The **backend** (FastAPI) is the kitchen -- where food is prepared and stored. The **API calls** are the waiters running back and forth between them. CORS is the security guard who decides which dining rooms are allowed to order from this kitchen.

## What You'll Learn
- The big picture: how frontend and backend connect
- Setting up a FastAPI backend
- What CORS is and why you need it
- Making React call YOUR backend (not just public APIs)
- A full working example: React form -> FastAPI -> return data -> display
- Running both servers at the same time

---

## 1. The Big Picture

```
┌─────────────────────────────────┐
│  BROWSER (User sees this)       │
│                                 │
│  React App (localhost:5173)     │
│  ┌───────────────────────────┐  │
│  │  Form, Buttons, Lists     │  │
│  │                           │  │
│  │  User clicks "Submit"     │  │
│  │         │                 │  │
│  │         ▼                 │  │
│  │  fetch("/api/tasks")      │──┼──── HTTP Request ────┐
│  │                           │  │                      │
│  │  Display the response  ◄──┼──┼── HTTP Response ──┐  │
│  └───────────────────────────┘  │                   │  │
└─────────────────────────────────┘                   │  │
                                                      │  │
┌─────────────────────────────────┐                   │  │
│  SERVER                         │                   │  │
│                                 │                   │  │
│  FastAPI (localhost:8000)       │                   │  │
│  ┌───────────────────────────┐  │                   │  │
│  │  Receives request      ◄──┼──┼───────────────────┘  │
│  │         │                 │  │                      │
│  │         ▼                 │  │                      │
│  │  Processes data           │  │                      │
│  │  (validate, save to DB)   │  │                      │
│  │         │                 │  │                      │
│  │         ▼                 │  │                      │
│  │  Returns JSON response ───┼──┼──────────────────────┘
│  └───────────────────────────┘  │
│                                 │
│  Database (SQLite)              │
└─────────────────────────────────┘
```

### The Flow
1. User interacts with React UI (types in form, clicks button)
2. React sends an HTTP request to FastAPI (using `fetch` or `axios`)
3. FastAPI receives the request, processes it (maybe saves to database)
4. FastAPI sends back a JSON response
5. React receives the response and updates the UI

This is the same flow whether you're building a todo app, a social network, or an e-commerce site.

---

## 2. Setting Up the FastAPI Backend

Let's build a simple backend that manages a list of messages.

### Backend File Structure
```
backend/
├── main.py
├── requirements.txt
└── venv/
```

### `requirements.txt`
```
fastapi
uvicorn
```

### `main.py`
```python
from fastapi import FastAPI
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI()

# ── In-memory storage (for simplicity) ──────────────────
messages = [
    {"id": 1, "author": "Alice", "text": "Hello, world!"},
    {"id": 2, "author": "Bob", "text": "React is awesome!"},
]
next_id = 3

# ── Pydantic model for request validation ───────────────
class MessageCreate(BaseModel):
    author: str
    text: str

class MessageResponse(BaseModel):
    id: int
    author: str
    text: str

# ── API Endpoints ──────────────────────────────────────
@app.get("/api/messages", response_model=List[MessageResponse])
def get_messages():
    return messages

@app.get("/api/messages/{message_id}", response_model=MessageResponse)
def get_message(message_id: int):
    for msg in messages:
        if msg["id"] == message_id:
            return msg
    raise HTTPException(status_code=404, detail="Message not found")

@app.post("/api/messages", response_model=MessageResponse)
def create_message(message: MessageCreate):
    global next_id
    new_message = {
        "id": next_id,
        "author": message.author,
        "text": message.text,
    }
    messages.append(new_message)
    next_id += 1
    return new_message

@app.delete("/api/messages/{message_id}")
def delete_message(message_id: int):
    global messages
    messages = [m for m in messages if m["id"] != message_id]
    return {"message": "Deleted successfully"}
```

### Run the Backend
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

Now your API is running at `http://localhost:8000`. You can test it at `http://localhost:8000/docs` (FastAPI's auto-generated docs).

---

## 3. CORS: What and Why

If you try to fetch from React (localhost:5173) to FastAPI (localhost:8000) right now, you'll get this error:

```
Access to fetch at 'http://localhost:8000/api/messages' from origin 
'http://localhost:5173' has been blocked by CORS policy
```

### What Is CORS?

**CORS** (Cross-Origin Resource Sharing) is a browser security feature. It prevents a website from making requests to a different domain/port unless the server explicitly allows it.

- **Same origin:** `localhost:5173` -> `localhost:5173` (allowed)
- **Different origin:** `localhost:5173` -> `localhost:8000` (blocked by default!)

This protects users from malicious websites making unauthorized API calls.

### The Fix: Add CORS Middleware to FastAPI

```python
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",  # React dev server (Vite)
        "http://localhost:3000",  # Alternative port
    ],
    allow_credentials=True,
    allow_methods=["*"],     # Allow all HTTP methods (GET, POST, PUT, DELETE)
    allow_headers=["*"],     # Allow all headers
)

# ... your routes below ...
```

### What Each Setting Does

| Setting | Purpose |
|---------|---------|
| `allow_origins` | Which domains can access your API |
| `allow_credentials` | Allow cookies/auth headers |
| `allow_methods=["*"]` | Allow all HTTP methods |
| `allow_headers=["*"]` | Allow all request headers |

> **Security note:** In production, replace `"*"` with specific origins, methods, and headers. `["*"]` is fine for development.

### Updated `main.py` with CORS

```python
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List

app = FastAPI()

# CORS -- allow React to connect
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Data ────────────────────────────────────────────────
messages = [
    {"id": 1, "author": "Alice", "text": "Hello, world!"},
    {"id": 2, "author": "Bob", "text": "React is awesome!"},
]
next_id = 3

class MessageCreate(BaseModel):
    author: str
    text: str

class MessageResponse(BaseModel):
    id: int
    author: str
    text: str

# ── Endpoints ───────────────────────────────────────────
@app.get("/api/messages", response_model=List[MessageResponse])
def get_messages():
    return messages

@app.post("/api/messages", response_model=MessageResponse)
def create_message(message: MessageCreate):
    global next_id
    new_message = {"id": next_id, "author": message.author, "text": message.text}
    messages.append(new_message)
    next_id += 1
    return new_message

@app.delete("/api/messages/{message_id}")
def delete_message(message_id: int):
    global messages
    messages = [m for m in messages if m["id"] != message_id]
    return {"message": "Deleted"}
```

---

## 4. React Frontend Calling Your Backend

### API Helper File

Create a file to keep all API calls organized:

```jsx
// src/api.js
const API_URL = "http://localhost:8000/api";

export async function getMessages() {
    const response = await fetch(`${API_URL}/messages`);
    if (!response.ok) throw new Error("Failed to fetch messages");
    return response.json();
}

export async function createMessage(author, text) {
    const response = await fetch(`${API_URL}/messages`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ author, text }),
    });
    if (!response.ok) throw new Error("Failed to create message");
    return response.json();
}

export async function deleteMessage(id) {
    const response = await fetch(`${API_URL}/messages/${id}`, {
        method: "DELETE",
    });
    if (!response.ok) throw new Error("Failed to delete message");
    return response.json();
}
```

### Message List Component

```jsx
// src/components/MessageList.jsx
import { useState, useEffect } from "react";
import { getMessages, deleteMessage } from "../api";

function MessageList({ refreshTrigger }) {
    const [messages, setMessages] = useState([]);
    const [loading, setLoading] = useState(true);
    const [error, setError] = useState(null);

    const fetchMessages = async () => {
        try {
            const data = await getMessages();
            setMessages(data);
        } catch (err) {
            setError(err.message);
        } finally {
            setLoading(false);
        }
    };

    // Fetch on mount and when refreshTrigger changes
    useEffect(() => {
        fetchMessages();
    }, [refreshTrigger]);

    const handleDelete = async (id) => {
        try {
            await deleteMessage(id);
            // Remove from local state (instant UI update)
            setMessages(messages.filter((m) => m.id !== id));
        } catch (err) {
            alert("Failed to delete: " + err.message);
        }
    };

    if (loading) return <p>Loading messages...</p>;
    if (error) return <p style={{ color: "red" }}>Error: {error}</p>;

    return (
        <div>
            <h2>Messages ({messages.length})</h2>
            {messages.length === 0 ? (
                <p>No messages yet. Be the first to post!</p>
            ) : (
                <ul style={{ listStyle: "none", padding: 0 }}>
                    {messages.map((msg) => (
                        <li
                            key={msg.id}
                            style={{
                                border: "1px solid #ddd",
                                padding: "12px",
                                marginBottom: "8px",
                                borderRadius: "8px",
                                display: "flex",
                                justifyContent: "space-between",
                                alignItems: "center",
                            }}
                        >
                            <div>
                                <strong>{msg.author}:</strong> {msg.text}
                            </div>
                            <button
                                onClick={() => handleDelete(msg.id)}
                                style={{
                                    background: "#ff4444",
                                    color: "white",
                                    border: "none",
                                    padding: "6px 12px",
                                    borderRadius: "4px",
                                    cursor: "pointer",
                                }}
                            >
                                Delete
                            </button>
                        </li>
                    ))}
                </ul>
            )}
        </div>
    );
}

export default MessageList;
```

### Message Form Component

```jsx
// src/components/MessageForm.jsx
import { useState } from "react";
import { createMessage } from "../api";

function MessageForm({ onMessageCreated }) {
    const [author, setAuthor] = useState("");
    const [text, setText] = useState("");
    const [submitting, setSubmitting] = useState(false);
    const [error, setError] = useState(null);

    const handleSubmit = async (event) => {
        event.preventDefault();
        setSubmitting(true);
        setError(null);

        try {
            await createMessage(author, text);
            setAuthor("");
            setText("");
            onMessageCreated();  // Tell parent to refresh the list
        } catch (err) {
            setError(err.message);
        } finally {
            setSubmitting(false);
        }
    };

    return (
        <form onSubmit={handleSubmit} style={{ marginBottom: "24px" }}>
            <h2>Post a Message</h2>
            
            <div style={{ marginBottom: "8px" }}>
                <input
                    type="text"
                    value={author}
                    onChange={(e) => setAuthor(e.target.value)}
                    placeholder="Your name"
                    required
                    style={{ padding: "8px", width: "200px" }}
                />
            </div>
            
            <div style={{ marginBottom: "8px" }}>
                <textarea
                    value={text}
                    onChange={(e) => setText(e.target.value)}
                    placeholder="Your message"
                    required
                    rows={3}
                    style={{ padding: "8px", width: "100%", maxWidth: "400px" }}
                />
            </div>
            
            <button
                type="submit"
                disabled={submitting}
                style={{ padding: "8px 24px" }}
            >
                {submitting ? "Posting..." : "Post Message"}
            </button>
            
            {error && <p style={{ color: "red" }}>Error: {error}</p>}
        </form>
    );
}

export default MessageForm;
```

### App Component -- Putting It Together

```jsx
// src/App.jsx
import { useState } from "react";
import MessageForm from "./components/MessageForm";
import MessageList from "./components/MessageList";

function App() {
    // This counter triggers a refresh when a new message is created
    const [refreshTrigger, setRefreshTrigger] = useState(0);

    const handleMessageCreated = () => {
        setRefreshTrigger((prev) => prev + 1);
    };

    return (
        <div style={{ maxWidth: "600px", margin: "0 auto", padding: "20px" }}>
            <h1>Message Board</h1>
            <MessageForm onMessageCreated={handleMessageCreated} />
            <MessageList refreshTrigger={refreshTrigger} />
        </div>
    );
}

export default App;
```

---

## 5. Running Both Servers

You need TWO terminal windows/tabs running at the same time:

### Terminal 1: Backend (FastAPI)
```bash
cd backend
uvicorn main:app --reload --port 8000
```

### Terminal 2: Frontend (React)
```bash
cd frontend
npm run dev
```

Now:
- React runs at `http://localhost:5173`
- FastAPI runs at `http://localhost:8000`
- React makes API calls to FastAPI
- FastAPI docs are at `http://localhost:8000/docs`

### Architecture Summary

```
Terminal 1:                    Terminal 2:
┌──────────────────┐          ┌──────────────────┐
│ FastAPI Backend   │          │ React Frontend   │
│ localhost:8000    │◄────────►│ localhost:5173    │
│                   │  HTTP    │                   │
│ - /api/messages   │ requests │ - MessageForm     │
│ - /api/messages/1 │          │ - MessageList     │
│ - /docs           │          │ - App             │
└──────────────────┘          └──────────────────┘
```

---

## 6. Pro Tips

### Use Environment Variables for API URL

Don't hardcode `localhost:8000`:

```jsx
// src/api.js
const API_URL = import.meta.env.VITE_API_URL || "http://localhost:8000/api";
```

Create a `.env` file in your React project root:
```
VITE_API_URL=http://localhost:8000/api
```

In production, you'd change this to your deployed backend URL.

### Using Axios Instead

```jsx
// src/api.js (with axios)
import axios from "axios";

const api = axios.create({
    baseURL: "http://localhost:8000/api",
});

export const getMessages = async () => {
    const response = await api.get("/messages");
    return response.data;
};

export const createMessage = async (author, text) => {
    const response = await api.post("/messages", { author, text });
    return response.data;
};

export const deleteMessage = async (id) => {
    const response = await api.delete(`/messages/${id}`);
    return response.data;
};
```

### Common Debugging Steps

1. **Check if backend is running:** Open `http://localhost:8000/docs` in browser
2. **Check CORS:** If you see CORS errors in console, make sure the middleware is added with the correct origin
3. **Check network tab:** In browser DevTools (F12), go to the Network tab to see if requests are being sent and what responses come back
4. **Check terminal output:** FastAPI's terminal shows every request it receives

---

## Key Takeaways

1. **Frontend (React) and backend (FastAPI) are separate applications** running on different ports
2. They communicate through **HTTP requests** (GET, POST, PUT, DELETE)
3. **CORS middleware** is required so the browser allows React to talk to FastAPI
4. Keep API calls in a **separate file** (`api.js`) for organization
5. Always handle **loading and error states** when fetching data
6. Use a **refresh trigger** or **callback function** to update the UI after creating/deleting data
7. Run both servers in **separate terminals** simultaneously
8. Use **environment variables** for the API URL so it's easy to change between development and production

---

## Try It Yourself

1. Run the backend and test it at `http://localhost:8000/docs`
2. Create the React frontend and get it fetching messages from your backend
3. Add the message form and verify you can create new messages
4. Add the delete button and verify messages can be removed
5. Add an "Edit" feature: click a message to edit its text
