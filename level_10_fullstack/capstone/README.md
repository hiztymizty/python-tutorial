# Full-Stack Task Manager -- Capstone Project (Level 10)

## What You're Building

A **Task Manager** application where you can add, complete, and delete tasks.
This project brings together everything you've learned: Python, databases,
APIs, and frontend development into one cohesive full-stack application.

## Architecture

```
+-------------------+     HTTP Requests      +-------------------+     SQLAlchemy     +-------------------+
|                   |  (GET, POST, PUT, DEL) |                   |    (Python ORM)   |                   |
|   React (Vite)    | ---------------------> |   FastAPI Server  | ----------------> |  SQLite Database  |
|   Browser :5173   | <--------------------- |   localhost:8000  | <---------------- |   tasks.db file   |
|                   |     JSON Responses     |                   |     SQL Queries   |                   |
+-------------------+                        +-------------------+                   +-------------------+
      Frontend                                     Backend                                Database
```

**How it works:**
1. The **React frontend** runs in your browser and displays the user interface.
2. When you interact with the app (add a task, check it off, etc.), React sends
   an **HTTP request** to the FastAPI backend.
3. The **FastAPI backend** receives the request, uses **SQLAlchemy** to talk to
   the **SQLite database**, and returns a JSON response.
4. React updates the UI with the response data.

## Features

- **Add tasks** -- Create new tasks with a title and optional description
- **Mark complete/incomplete** -- Toggle tasks between done and not done
- **Delete tasks** -- Remove tasks you no longer need
- **Filter by status** -- View all tasks, only active ones, or only completed ones

## Project Structure

```
capstone/
├── README.md              <-- You are here
├── backend/
│   ├── requirements.txt   <-- Python dependencies
│   ├── database.py        <-- Database connection setup
│   ├── models.py          <-- SQLAlchemy data models
│   ├── schemas.py         <-- Pydantic request/response schemas
│   └── main.py            <-- FastAPI application & endpoints
└── frontend/
    ├── README.md           <-- Frontend-specific setup guide
    ├── package.json        <-- Node.js dependencies
    ├── index.html          <-- HTML entry point
    └── src/
        ├── main.jsx        <-- React entry point
        ├── App.jsx         <-- Main app component with routing
        ├── api.js          <-- API helper functions (axios)
        └── components/
            ├── TaskList.jsx  <-- Task list page with filters
            ├── TaskForm.jsx  <-- Form to create new tasks
            └── TaskItem.jsx  <-- Individual task display
```

## Setup Instructions

### Backend Setup

1. Open a terminal and navigate to the `backend/` folder:
   ```bash
   cd backend
   ```

2. (Recommended) Create and activate a virtual environment:
   ```bash
   python -m venv venv

   # On Windows:
   venv\Scripts\activate

   # On macOS/Linux:
   source venv/bin/activate
   ```

3. Install the Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Start the FastAPI server:
   ```bash
   uvicorn main:app --reload
   ```
   The backend will be running at **http://localhost:8000**.
   Visit **http://localhost:8000/docs** to see the interactive API documentation.

### Frontend Setup

1. Open a **new/separate** terminal and navigate to the `frontend/` folder:
   ```bash
   cd frontend
   ```

2. Install the Node.js dependencies:
   ```bash
   npm install
   ```

3. Start the Vite development server:
   ```bash
   npm run dev
   ```
   The frontend will be running at **http://localhost:5173**.

### Running Both Together

You need **two terminal windows** running simultaneously:
- **Terminal 1:** Backend server (`uvicorn main:app --reload` in `backend/`)
- **Terminal 2:** Frontend server (`npm run dev` in `frontend/`)

Open your browser to **http://localhost:5173** and start managing tasks!

## API Endpoints Reference

| Method | Endpoint          | Description                          |
|--------|-------------------|--------------------------------------|
| GET    | /                 | API info & link to docs              |
| GET    | /tasks            | List all tasks (?completed=true/false)|
| POST   | /tasks            | Create a new task                    |
| GET    | /tasks/{task_id}  | Get a single task by ID              |
| PUT    | /tasks/{task_id}  | Update a task (title, desc, status)  |
| DELETE | /tasks/{task_id}  | Delete a task                        |

## Technologies Used

- **Frontend:** React 18, React Router, Axios, Vite
- **Backend:** Python, FastAPI, SQLAlchemy, Pydantic
- **Database:** SQLite (file-based, no setup needed)
