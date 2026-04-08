# ============================================
# Library Management System -- Library Class
# ============================================
# The Library is the main "manager" class.
# It HAS books and HAS members (composition!).
# It coordinates lending, returning, and searching.
#
# Concepts used:
# - Composition (Library HAS Books and Members)
# - Encapsulation (internal lists are managed through methods)
# - Magic methods (__str__, __len__)
# ============================================

from book import Book
from member import Member


class Library:
    """A library that manages books and members.

    This is the "composition" class -- it CONTAINS Book and Member objects
    and coordinates the interactions between them.
    """

    def __init__(self, name):
        self.name = name
        self._books = []      # HAS a list of Book objects
        self._members = []    # HAS a list of Member objects

    # --- Book management ---

    def add_book(self, title, author, isbn):
        """Add a new book to the library catalog.

        Returns:
            The new Book object, or None if ISBN already exists.
        """
        # Check for duplicate ISBN
        for book in self._books:
            if book.isbn == isbn:
                print(f"  A book with ISBN {isbn} already exists!")
                return None

        new_book = Book(title, author, isbn)
        self._books.append(new_book)
        print(f'  Added: "{title}" by {author}')
        return new_book

    def remove_book(self, isbn):
        """Remove a book by ISBN (only if not currently borrowed).

        Returns:
            True if removed, False otherwise.
        """
        for book in self._books:
            if book.isbn == isbn:
                if book.is_borrowed:
                    print(f'  Cannot remove "{book.title}" -- currently borrowed by {book.borrowed_by}!')
                    return False
                self._books.remove(book)
                print(f'  Removed: "{book.title}"')
                return True
        print(f"  No book found with ISBN {isbn}.")
        return False

    def find_book_by_isbn(self, isbn):
        """Find a specific book by ISBN."""
        for book in self._books:
            if book.isbn == isbn:
                return book
        return None

    # --- Member management ---

    def register_member(self, name):
        """Register a new member.

        Returns:
            The new Member object.
        """
        new_member = Member(name)
        self._members.append(new_member)
        print(f"  Registered: {new_member.name} (ID: {new_member.member_id})")
        return new_member

    def find_member_by_id(self, member_id):
        """Find a member by their ID."""
        for member in self._members:
            if member.member_id == member_id:
                return member
        return None

    def find_member_by_name(self, name):
        """Find members by name (partial match, case-insensitive)."""
        matches = []
        for member in self._members:
            if name.lower() in member.name.lower():
                matches.append(member)
        return matches

    # --- Lending operations ---

    def lend_book(self, isbn, member_id):
        """Lend a book to a member.

        Returns:
            True if successful, False otherwise.
        """
        book = self.find_book_by_isbn(isbn)
        if not book:
            print(f"  Book with ISBN {isbn} not found!")
            return False

        member = self.find_member_by_id(member_id)
        if not member:
            print(f"  Member with ID {member_id} not found!")
            return False

        if book.is_borrowed:
            print(f'  "{book.title}" is already borrowed by {book.borrowed_by}.')
            return False

        if not member.can_borrow:
            print(f"  {member.name} has reached the borrowing limit!")
            return False

        # All checks passed -- lend the book
        book.borrow(member.name)
        member.borrow_book(book.title)
        print(f'  "{book.title}" lent to {member.name}.')
        return True

    def return_book(self, isbn, member_id):
        """Return a borrowed book.

        Returns:
            True if successful, False otherwise.
        """
        book = self.find_book_by_isbn(isbn)
        if not book:
            print(f"  Book with ISBN {isbn} not found!")
            return False

        member = self.find_member_by_id(member_id)
        if not member:
            print(f"  Member with ID {member_id} not found!")
            return False

        if not book.is_borrowed:
            print(f'  "{book.title}" is not currently borrowed.')
            return False

        if book.borrowed_by != member.name:
            print(f'  "{book.title}" was not borrowed by {member.name}.')
            return False

        # All checks passed -- return the book
        book.return_book()
        member.return_book(book.title)
        print(f'  "{book.title}" returned by {member.name}. Thank you!')
        return True

    # --- Search ---

    def search_books(self, query):
        """Search books by title or author (partial match, case-insensitive).

        Returns:
            List of matching Book objects.
        """
        query_lower = query.lower()
        results = []
        for book in self._books:
            if (query_lower in book.title.lower() or
                    query_lower in book.author.lower()):
                results.append(book)
        return results

    # --- Display ---

    def show_all_books(self):
        """Display all books in the library."""
        print(f"\n  === {self.name} -- All Books ({len(self._books)}) ===")
        if not self._books:
            print("  (No books in the library)")
            return
        for i, book in enumerate(self._books, 1):
            print(f"  {i}. {book}")

    def show_available_books(self):
        """Display only available (not borrowed) books."""
        available = [b for b in self._books if b.is_available]
        print(f"\n  === Available Books ({len(available)}/{len(self._books)}) ===")
        if not available:
            print("  (No books available)")
            return
        for i, book in enumerate(available, 1):
            print(f"  {i}. {book}")

    def show_all_members(self):
        """Display all registered members."""
        print(f"\n  === {self.name} -- All Members ({len(self._members)}) ===")
        if not self._members:
            print("  (No registered members)")
            return
        for i, member in enumerate(self._members, 1):
            print(f"  {i}. {member}")

    def show_statistics(self):
        """Display library statistics."""
        total_books = len(self._books)
        borrowed = sum(1 for b in self._books if b.is_borrowed)
        available = total_books - borrowed

        print(f"\n  === {self.name} -- Statistics ===")
        print(f"  Total books:     {total_books}")
        print(f"  Available:       {available}")
        print(f"  Borrowed:        {borrowed}")
        print(f"  Total members:   {len(self._members)}")
        if self._members:
            active = sum(1 for m in self._members if m.num_borrowed > 0)
            print(f"  Active borrowers: {active}")

    # --- Magic methods ---

    def __str__(self):
        return (f"{self.name}: {len(self._books)} books, "
                f"{len(self._members)} members")

    def __len__(self):
        """len(library) returns total number of books."""
        return len(self._books)


# --- Quick test (only runs if you run this file directly) ---
if __name__ == "__main__":
    print("=== Testing Library Class ===")
    print()

    lib = Library("City Central Library")

    # Add books
    print("--- Adding Books ---")
    lib.add_book("1984", "George Orwell", "978-0451524935")
    lib.add_book("To Kill a Mockingbird", "Harper Lee", "978-0061120084")
    lib.add_book("The Great Gatsby", "F. Scott Fitzgerald", "978-0743273565")
    lib.add_book("Dune", "Frank Herbert", "978-0441013593")
    lib.add_book("The Hobbit", "J.R.R. Tolkien", "978-0547928227")

    # Register members
    print("\n--- Registering Members ---")
    lib.register_member("Alice Johnson")
    lib.register_member("Bob Smith")
    lib.register_member("Carol White")

    # Show everything
    lib.show_all_books()
    lib.show_all_members()

    # Lend books
    print("\n--- Lending Books ---")
    lib.lend_book("978-0451524935", "MEM0001")   # Alice borrows 1984
    lib.lend_book("978-0441013593", "MEM0001")   # Alice borrows Dune
    lib.lend_book("978-0061120084", "MEM0002")   # Bob borrows Mockingbird

    # Try to borrow an already-borrowed book
    lib.lend_book("978-0451524935", "MEM0003")   # Should fail

    lib.show_all_books()
    lib.show_available_books()

    # Return a book
    print("\n--- Returning Books ---")
    lib.return_book("978-0451524935", "MEM0001")  # Alice returns 1984

    # Search
    print("\n--- Searching ---")
    results = lib.search_books("the")
    print(f"  Search results for 'the': {len(results)} found")
    for book in results:
        print(f"    {book}")

    # Statistics
    lib.show_statistics()
