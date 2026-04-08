# ============================================
# Library Management System -- Book Class
# ============================================
# A Book is a single book in the library.
# It knows its title, author, ISBN, and whether it's borrowed.
#
# Concepts used:
# - Encapsulation (@property for is_borrowed)
# - Magic methods (__str__, __repr__, __eq__)
# ============================================


class Book:
    """Represents a single book in the library."""

    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn          # International Standard Book Number
        self._is_borrowed = False
        self._borrowed_by = None  # Will hold the member's name

    # --- Properties (encapsulation) ---

    @property
    def is_borrowed(self):
        """Check if this book is currently borrowed."""
        return self._is_borrowed

    @property
    def borrowed_by(self):
        """Get the name of the member who borrowed this book."""
        return self._borrowed_by

    @property
    def is_available(self):
        """Check if this book is available to borrow."""
        return not self._is_borrowed

    # --- Methods ---

    def borrow(self, member_name):
        """Mark this book as borrowed by a member.

        Returns:
            True if successfully borrowed, False if already taken.
        """
        if self._is_borrowed:
            return False
        self._is_borrowed = True
        self._borrowed_by = member_name
        return True

    def return_book(self):
        """Mark this book as returned.

        Returns:
            True if successfully returned, False if it wasn't borrowed.
        """
        if not self._is_borrowed:
            return False
        self._is_borrowed = False
        self._borrowed_by = None
        return True

    # --- Magic methods ---

    def __str__(self):
        """Human-readable representation."""
        status = "BORROWED" if self._is_borrowed else "AVAILABLE"
        borrowed_info = f" (by {self._borrowed_by})" if self._is_borrowed else ""
        return f'"{self.title}" by {self.author} [ISBN: {self.isbn}] -- {status}{borrowed_info}'

    def __repr__(self):
        """Developer-friendly representation."""
        return f'Book("{self.title}", "{self.author}", "{self.isbn}")'

    def __eq__(self, other):
        """Two books are equal if they have the same ISBN."""
        if not isinstance(other, Book):
            return False
        return self.isbn == other.isbn


# --- Quick test (only runs if you run this file directly) ---
if __name__ == "__main__":
    print("=== Testing Book Class ===")
    print()

    book1 = Book("1984", "George Orwell", "978-0451524935")
    book2 = Book("To Kill a Mockingbird", "Harper Lee", "978-0061120084")
    book3 = Book("1984", "George Orwell", "978-0451524935")  # Same ISBN as book1

    print(f"Book 1: {book1}")
    print(f"Book 2: {book2}")
    print(f"Available? {book1.is_available}")
    print()

    # Borrow a book
    book1.borrow("Alice")
    print(f"After borrowing: {book1}")
    print(f"Borrowed by: {book1.borrowed_by}")
    print(f"Available? {book1.is_available}")
    print()

    # Try to borrow again (should fail)
    result = book1.borrow("Bob")
    print(f"Bob tries to borrow: {result}")
    print()

    # Return the book
    book1.return_book()
    print(f"After returning: {book1}")
    print()

    # Equality check (same ISBN)
    print(f"book1 == book3 (same ISBN)? {book1 == book3}")
    print(f"book1 == book2 (diff ISBN)? {book1 == book2}")
    print()

    print(f"repr: {repr(book1)}")
