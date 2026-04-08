# Level 6 Capstone: Library Management System

## The Project
You are building a **Library Management System** -- a program that manages
books and members. A librarian can add books, register members, lend books,
accept returns, and search the catalog.

This project uses **everything** you learned in Level 6:
- **Classes and Objects** -- Book, Member, Library
- **Encapsulation** -- Private attributes with @property
- **Inheritance** -- (optional extension: different book types)
- **Composition** -- Library HAS Books and HAS Members
- **Magic Methods** -- __str__, __repr__, __len__, __eq__
- **Polymorphism** -- Different book types can share the same interface

## Files
- `book.py` -- The Book class
- `member.py` -- The Member class
- `library.py` -- The Library class (composes Book and Member)
- `main.py` -- The menu-driven program that ties it all together

## How to Run
```
cd level_06_oop/capstone
python main.py
```

## Features
1. **Add books** to the library catalog
2. **Register members** with unique IDs
3. **Lend books** to members (tracks who has what)
4. **Return books** back to the library
5. **Search** for books by title or author
6. **View** all books, all members, or a specific member's borrowed books
7. **Statistics** about the library

## How It Works
- The Library class CONTAINS lists of Book and Member objects (composition)
- Each Book tracks whether it is borrowed and by whom
- Each Member tracks which books they have borrowed
- The main.py file provides a text menu for the user to interact with

## Extension Ideas (Try These!)
- Add different book types: Novel, Textbook, Magazine (inheritance!)
- Add due dates and overdue tracking
- Add a fine system for late returns
- Save/load library data to/from a file
- Add a waiting list for popular books
