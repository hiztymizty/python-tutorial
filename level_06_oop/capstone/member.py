# ============================================
# Library Management System -- Member Class
# ============================================
# A Member is a person registered at the library.
# They have a name, ID, and a list of borrowed books.
#
# Concepts used:
# - Encapsulation (_borrowed_books is protected)
# - Magic methods (__str__, __repr__, __len__, __eq__)
# - Composition (Member HAS a list of borrowed book titles)
# ============================================


class Member:
    """Represents a library member who can borrow books."""

    # Class attribute: tracks how many members exist
    _next_id = 1

    def __init__(self, name, member_id=None):
        self.name = name
        # Auto-generate ID if not provided
        if member_id:
            self.member_id = member_id
        else:
            self.member_id = f"MEM{Member._next_id:04d}"
            Member._next_id += 1
        self._borrowed_books = []   # List of book titles
        self._max_books = 5         # Maximum books a member can borrow

    # --- Properties ---

    @property
    def borrowed_books(self):
        """Get a copy of the borrowed books list (protects the original)."""
        return list(self._borrowed_books)

    @property
    def num_borrowed(self):
        """How many books is this member currently borrowing?"""
        return len(self._borrowed_books)

    @property
    def can_borrow(self):
        """Can this member borrow more books?"""
        return self.num_borrowed < self._max_books

    # --- Methods ---

    def borrow_book(self, book_title):
        """Record that this member has borrowed a book.

        Returns:
            True if successful, False if at max limit.
        """
        if not self.can_borrow:
            return False
        self._borrowed_books.append(book_title)
        return True

    def return_book(self, book_title):
        """Record that this member has returned a book.

        Returns:
            True if successful, False if they didn't have that book.
        """
        if book_title in self._borrowed_books:
            self._borrowed_books.remove(book_title)
            return True
        return False

    def has_book(self, book_title):
        """Check if this member has a specific book."""
        return book_title in self._borrowed_books

    def show_borrowed(self):
        """Display all books this member has borrowed."""
        if not self._borrowed_books:
            return f"  {self.name} has no borrowed books."
        lines = [f"  {self.name}'s borrowed books ({self.num_borrowed}/{self._max_books}):"]
        for i, title in enumerate(self._borrowed_books, 1):
            lines.append(f"    {i}. {title}")
        return "\n".join(lines)

    # --- Magic methods ---

    def __str__(self):
        """Human-readable string."""
        return (f"{self.name} (ID: {self.member_id}) "
                f"-- {self.num_borrowed} book(s) borrowed")

    def __repr__(self):
        """Developer-friendly string."""
        return f'Member("{self.name}", "{self.member_id}")'

    def __len__(self):
        """len(member) returns number of borrowed books."""
        return self.num_borrowed

    def __eq__(self, other):
        """Two members are equal if they have the same ID."""
        if not isinstance(other, Member):
            return False
        return self.member_id == other.member_id


# --- Quick test (only runs if you run this file directly) ---
if __name__ == "__main__":
    print("=== Testing Member Class ===")
    print()

    alice = Member("Alice Johnson")
    bob = Member("Bob Smith")

    print(f"Member 1: {alice}")
    print(f"Member 2: {bob}")
    print(f"Alice's ID: {alice.member_id}")
    print(f"Bob's ID: {bob.member_id}")
    print()

    # Borrow some books
    alice.borrow_book("1984")
    alice.borrow_book("Dune")
    alice.borrow_book("The Hobbit")

    bob.borrow_book("To Kill a Mockingbird")

    print(alice.show_borrowed())
    print()
    print(bob.show_borrowed())
    print()

    # Check properties
    print(f"Alice has {len(alice)} books")
    print(f"Alice can borrow more? {alice.can_borrow}")
    print(f"Alice has '1984'? {alice.has_book('1984')}")
    print()

    # Return a book
    alice.return_book("Dune")
    print("After returning 'Dune':")
    print(alice.show_borrowed())
    print()

    # Equality
    alice_copy = Member("Alice Johnson", "MEM0001")
    print(f"alice == alice_copy? {alice == alice_copy}")  # Same ID
    print(f"alice == bob? {alice == bob}")                # Different ID
