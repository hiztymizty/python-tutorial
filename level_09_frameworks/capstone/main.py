# ============================================
# Capstone: Bookmark Manager API
# ============================================
# This is the main application file -- the "brain" of your API.
# It brings together the database, models, and schemas to create
# a fully functional bookmark management system.
#
# To run:
#   cd capstone
#   uvicorn main:app --reload
#
# Then open: http://127.0.0.1:8000/docs
# ============================================

from fastapi import FastAPI, HTTPException, Depends, Query
from sqlalchemy.orm import Session

from database import get_db, create_tables
from models import Bookmark
from schemas import BookmarkCreate, BookmarkUpdate, BookmarkResponse


# ---- Create the FastAPI App ----

app = FastAPI(
    title="Bookmark Manager API",
    description=(
        "A REST API for managing your favorite web links. "
        "Built with FastAPI, SQLAlchemy, and Pydantic. "
        "Level 9 Capstone Project."
    ),
    version="1.0.0",
)


# ---- Create Database Tables on Startup ----

@app.on_event("startup")
def startup():
    """Create database tables when the app starts."""
    create_tables()


# ---- Endpoints ----

# ---- 1. CREATE a Bookmark (POST /bookmarks) ----

@app.post("/bookmarks", response_model=BookmarkResponse, status_code=201)
def create_bookmark(bookmark: BookmarkCreate, db: Session = Depends(get_db)):
    """
    Create a new bookmark.

    Send a JSON body with:
    - **title**: Name of the bookmark (required)
    - **url**: The web URL (required)
    - **description**: Optional description
    - **tags**: Comma-separated tags (optional)
    """
    # Convert the Pydantic schema to a SQLAlchemy model
    db_bookmark = Bookmark(
        title=bookmark.title,
        url=bookmark.url,
        description=bookmark.description,
        tags=bookmark.tags or "",
    )

    # Save to database
    db.add(db_bookmark)
    db.commit()
    db.refresh(db_bookmark)  # Refresh to get the auto-generated id and created_at

    return db_bookmark


# ---- 2. READ All Bookmarks (GET /bookmarks) ----

@app.get("/bookmarks", response_model=list[BookmarkResponse])
def list_bookmarks(
    skip: int = Query(default=0, ge=0, description="Number of bookmarks to skip"),
    limit: int = Query(default=20, ge=1, le=100, description="Max bookmarks to return"),
    db: Session = Depends(get_db),
):
    """
    List all bookmarks with optional pagination.

    - **skip**: Number of items to skip (for pagination)
    - **limit**: Maximum number of items to return (1-100)
    """
    bookmarks = db.query(Bookmark).offset(skip).limit(limit).all()
    return bookmarks


# ---- 3. READ One Bookmark (GET /bookmarks/{id}) ----

@app.get("/bookmarks/{bookmark_id}", response_model=BookmarkResponse)
def get_bookmark(bookmark_id: int, db: Session = Depends(get_db)):
    """
    Get a single bookmark by its ID.

    Returns 404 if the bookmark doesn't exist.
    """
    bookmark = db.query(Bookmark).filter(Bookmark.id == bookmark_id).first()

    if bookmark is None:
        raise HTTPException(status_code=404, detail="Bookmark not found")

    return bookmark


# ---- 4. UPDATE a Bookmark (PUT /bookmarks/{id}) ----

@app.put("/bookmarks/{bookmark_id}", response_model=BookmarkResponse)
def update_bookmark(
    bookmark_id: int,
    bookmark_update: BookmarkUpdate,
    db: Session = Depends(get_db),
):
    """
    Update an existing bookmark.

    Send only the fields you want to change.
    Returns 404 if the bookmark doesn't exist.
    """
    # Find the bookmark
    bookmark = db.query(Bookmark).filter(Bookmark.id == bookmark_id).first()

    if bookmark is None:
        raise HTTPException(status_code=404, detail="Bookmark not found")

    # Update only the fields that were actually sent
    update_data = bookmark_update.model_dump(exclude_unset=True)
    for key, value in update_data.items():
        setattr(bookmark, key, value)

    db.commit()
    db.refresh(bookmark)

    return bookmark


# ---- 5. DELETE a Bookmark (DELETE /bookmarks/{id}) ----

@app.delete("/bookmarks/{bookmark_id}")
def delete_bookmark(bookmark_id: int, db: Session = Depends(get_db)):
    """
    Delete a bookmark by its ID.

    Returns 404 if the bookmark doesn't exist.
    """
    bookmark = db.query(Bookmark).filter(Bookmark.id == bookmark_id).first()

    if bookmark is None:
        raise HTTPException(status_code=404, detail="Bookmark not found")

    db.delete(bookmark)
    db.commit()

    return {"message": f"Bookmark '{bookmark.title}' deleted", "id": bookmark_id}


# ---- 6. SEARCH Bookmarks (GET /bookmarks/search) ----

@app.get("/bookmarks/search", response_model=list[BookmarkResponse])
def search_bookmarks(
    q: str = Query(default=None, description="Search in title and description"),
    tag: str = Query(default=None, description="Filter by tag"),
    limit: int = Query(default=10, ge=1, le=100, description="Max results"),
    db: Session = Depends(get_db),
):
    """
    Search bookmarks by text or tag.

    - **q**: Search term (searches title and description)
    - **tag**: Filter by a specific tag
    - **limit**: Maximum number of results

    At least one of 'q' or 'tag' must be provided.
    """
    if not q and not tag:
        raise HTTPException(
            status_code=400,
            detail="Provide at least 'q' (search text) or 'tag' parameter",
        )

    query = db.query(Bookmark)

    # Text search in title and description
    if q:
        search_term = f"%{q}%"
        query = query.filter(
            Bookmark.title.like(search_term) | Bookmark.description.like(search_term)
        )

    # Tag filter
    if tag:
        query = query.filter(Bookmark.tags.like(f"%{tag}%"))

    bookmarks = query.limit(limit).all()
    return bookmarks


# ---- 7. Home Route ----

@app.get("/")
def home():
    """Welcome page with API information."""
    return {
        "app": "Bookmark Manager API",
        "version": "1.0.0",
        "docs": "Visit /docs for interactive API documentation",
        "endpoints": {
            "POST /bookmarks": "Create a bookmark",
            "GET /bookmarks": "List all bookmarks",
            "GET /bookmarks/{id}": "Get one bookmark",
            "PUT /bookmarks/{id}": "Update a bookmark",
            "DELETE /bookmarks/{id}": "Delete a bookmark",
            "GET /bookmarks/search": "Search bookmarks",
        },
    }


# ---- Run with Python (alternative to uvicorn command) ----
if __name__ == "__main__":
    import uvicorn

    print("=" * 50)
    print("  Bookmark Manager API")
    print("=" * 50)
    print("  Docs:   http://127.0.0.1:8000/docs")
    print("  API:    http://127.0.0.1:8000/bookmarks")
    print("=" * 50)

    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)


# ============================================
# HOW THIS ALL FITS TOGETHER
# ============================================
#
# 1. CLIENT sends a request (e.g., POST /bookmarks with JSON body)
#
# 2. FASTAPI receives the request and:
#    a. Reads the path/query parameters
#    b. Validates the JSON body against the Pydantic schema
#    c. Injects a database session via Depends(get_db)
#
# 3. YOUR FUNCTION runs:
#    a. Uses the database session to query/modify data
#    b. Uses SQLAlchemy models to interact with the database
#    c. Returns data (SQLAlchemy objects or dicts)
#
# 4. FASTAPI converts the return value:
#    a. Validates against response_model (Pydantic schema)
#    b. Converts to JSON
#    c. Sends the response to the client
#
# The flow:
#   Request -> Pydantic validation -> Your code -> SQLAlchemy -> Database
#   Database -> SQLAlchemy -> Your code -> Pydantic formatting -> Response
#
# ============================================
# CONGRATULATIONS!
# ============================================
# You've built a complete REST API with:
#   - FastAPI (web framework)
#   - SQLAlchemy (database ORM)
#   - Pydantic (data validation)
#   - SQLite (database)
#   - Full CRUD operations
#   - Search functionality
#   - Automatic documentation
#
# This is the same architecture used in production APIs at real companies.
# The only differences in production are:
#   - PostgreSQL instead of SQLite
#   - Authentication (JWT tokens, OAuth)
#   - Deployment (Docker, cloud hosting)
#   - More complex relationships between models
#
# But the pattern is exactly the same. Well done!
# ============================================
