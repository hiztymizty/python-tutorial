# Level 9 Capstone Project: Bookmark Manager API

## The Challenge

Build a **Bookmark Manager API** -- a backend service where users can save,
organize, search, and manage their favorite web links.

Think of it like building the backend for a browser bookmarks feature,
but as a REST API that any app could use.

---

## What You're Building

A FastAPI application with:

- **SQLAlchemy** for database storage (SQLite)
- **Pydantic** for data validation
- **Full CRUD** operations for bookmarks
- **Search** functionality
- **Automatic docs** at `/docs`

---

## The Bookmark Model

Each bookmark has:

| Field       | Type     | Required | Notes                          |
|-------------|----------|----------|--------------------------------|
| id          | int      | auto     | Primary key, auto-increment    |
| title       | str      | yes      | Name of the bookmark           |
| url         | str      | yes      | The web URL                    |
| description | str      | no       | Optional description           |
| tags        | str      | no       | Comma-separated tags           |
| created_at  | datetime | auto     | When the bookmark was created  |

---

## API Endpoints

| Method | Endpoint                | Description              |
|--------|-------------------------|--------------------------|
| POST   | `/bookmarks`            | Create a new bookmark    |
| GET    | `/bookmarks`            | List all bookmarks       |
| GET    | `/bookmarks/{id}`       | Get a single bookmark    |
| PUT    | `/bookmarks/{id}`       | Update a bookmark        |
| DELETE | `/bookmarks/{id}`       | Delete a bookmark        |
| GET    | `/bookmarks/search`     | Search bookmarks         |

### Search Query Parameters

- `q` -- Search in title and description
- `tag` -- Filter by tag
- `limit` -- Max results (default 10)

---

## Project Structure

```
capstone/
    README.md       -- This file (project description)
    database.py     -- Database setup and session management
    models.py       -- SQLAlchemy models (the database tables)
    schemas.py      -- Pydantic schemas (request/response validation)
    main.py         -- FastAPI app with all endpoints
```

---

## How to Run

```bash
# 1. Install dependencies
pip install fastapi uvicorn sqlalchemy pydantic

# 2. Start the server
cd capstone
uvicorn main:app --reload

# 3. Open the interactive docs
# Visit http://127.0.0.1:8000/docs in your browser
```

---

## Step-by-Step Guide

If you want to build this from scratch instead of looking at the solution:

### Step 1: Database Setup (`database.py`)
- Create a SQLAlchemy engine pointing to `bookmarks.db`
- Create a `SessionLocal` class
- Create a `Base` class for models
- Write a `get_db()` function that yields a session

### Step 2: Models (`models.py`)
- Define a `Bookmark` class with all the fields above
- Make sure `id` auto-increments and `created_at` auto-fills

### Step 3: Schemas (`schemas.py`)
- Create `BookmarkCreate` -- what the client sends (no id, no created_at)
- Create `BookmarkUpdate` -- all fields optional (for partial updates)
- Create `BookmarkResponse` -- what the server returns (includes id, created_at)
- Add validation: URL must not be empty, title min 1 char

### Step 4: API Endpoints (`main.py`)
- Wire up all CRUD endpoints
- Add the search endpoint
- Use `Depends(get_db)` for database sessions

### Step 5: Test It!
- Use the `/docs` page to test every endpoint
- Try creating, reading, updating, and deleting bookmarks
- Test the search functionality
- Try sending invalid data and see the validation errors

---

## Stretch Goals (Optional)

Once the basics work, try adding:

1. **Pagination** -- Add `skip` and `limit` to the list endpoint
2. **Sorting** -- Sort by title, date, or a custom order
3. **Bulk Delete** -- Delete multiple bookmarks at once
4. **Export** -- Add a `/bookmarks/export` endpoint that returns all bookmarks as JSON
5. **Import** -- Add a `/bookmarks/import` endpoint that accepts a list of bookmarks
6. **Tags as a list** -- Instead of comma-separated strings, use a proper tags relationship

---

Good luck! Remember: the `/docs` page is your best friend for testing.
