# ============================================
# Capstone: SQLAlchemy Models
# ============================================
# Models define the structure of your database tables.
# Each class = one table. Each attribute = one column.
#
# This is the "blueprint" for how data is stored.
# ============================================

from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, DateTime

from database import Base


class Bookmark(Base):
    """
    The Bookmark model -- represents a saved web link.

    Table: bookmarks
    Columns:
        id          - Unique identifier (auto-assigned)
        title       - Name of the bookmark (required)
        url         - The web URL (required)
        description - Optional description of the link
        tags        - Comma-separated tags (e.g., "python,tutorial,web")
        created_at  - When the bookmark was saved (auto-filled)
    """
    __tablename__ = "bookmarks"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    title = Column(String(200), nullable=False)
    url = Column(String(2000), nullable=False)
    description = Column(Text, nullable=True)
    tags = Column(String(500), nullable=True, default="")
    created_at = Column(DateTime, default=datetime.now)

    def __repr__(self):
        return f"<Bookmark(id={self.id}, title='{self.title}', url='{self.url}')>"

    # ---- Helper Methods ----

    def get_tags_list(self):
        """Return tags as a list instead of a comma-separated string."""
        if not self.tags:
            return []
        return [tag.strip() for tag in self.tags.split(",") if tag.strip()]

    def set_tags_from_list(self, tags_list):
        """Set tags from a list, storing as comma-separated string."""
        self.tags = ", ".join(tags_list) if tags_list else ""


# ---- Notes for the student ----
#
# WHY STORE TAGS AS A COMMA-SEPARATED STRING?
#
# In a real production app, you'd use a separate "tags" table with
# a many-to-many relationship. But for learning purposes, storing
# tags as a simple string keeps things simple.
#
# Production approach (for later):
#
# class Tag(Base):
#     __tablename__ = "tags"
#     id = Column(Integer, primary_key=True)
#     name = Column(String(50), unique=True)
#
# class BookmarkTag(Base):
#     __tablename__ = "bookmark_tags"
#     bookmark_id = Column(Integer, ForeignKey("bookmarks.id"))
#     tag_id = Column(Integer, ForeignKey("tags.id"))
#
# This lets you query things like "all bookmarks tagged 'python'"
# much more efficiently. But our simple approach works great for learning!
