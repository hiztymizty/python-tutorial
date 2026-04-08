# ============================================
# Library Management System -- Main Program
# ============================================
# This is the entry point. It provides a menu interface
# for the user to interact with the library.
#
# Run this file:  python main.py
#
# Concepts used:
# - All OOP concepts from Level 6!
# - Composition (Library contains Books and Members)
# - Encapsulation (interact through methods, not raw data)
# - Polymorphism (all objects know how to __str__ themselves)
# ============================================

from library import Library


def print_menu():
    """Display the main menu options."""
    print()
    print("=" * 50)
    print("       LIBRARY MANAGEMENT SYSTEM")
    print("=" * 50)
    print("  1. Add a book")
    print("  2. Register a member")
    print("  3. Lend a book")
    print("  4. Return a book")
    print("  5. Search for books")
    print("  6. Show all books")
    print("  7. Show available books")
    print("  8. Show all members")
    print("  9. Show member's borrowed books")
    print("  10. Library statistics")
    print("  0. Exit")
    print("=" * 50)


def add_book(library):
    """Prompt user to add a new book."""
    print("\n--- Add a New Book ---")
    title = input("  Title: ").strip()
    if not title:
        print("  Title cannot be empty!")
        return
    author = input("  Author: ").strip()
    if not author:
        print("  Author cannot be empty!")
        return
    isbn = input("  ISBN: ").strip()
    if not isbn:
        print("  ISBN cannot be empty!")
        return
    library.add_book(title, author, isbn)


def register_member(library):
    """Prompt user to register a new member."""
    print("\n--- Register a New Member ---")
    name = input("  Full name: ").strip()
    if not name:
        print("  Name cannot be empty!")
        return
    library.register_member(name)


def lend_book(library):
    """Prompt user to lend a book to a member."""
    print("\n--- Lend a Book ---")
    library.show_available_books()
    print()
    isbn = input("  Enter book ISBN: ").strip()
    if not isbn:
        return

    library.show_all_members()
    print()
    member_id = input("  Enter member ID: ").strip().upper()
    if not member_id:
        return

    library.lend_book(isbn, member_id)


def return_book(library):
    """Prompt user to return a book."""
    print("\n--- Return a Book ---")
    isbn = input("  Enter book ISBN: ").strip()
    if not isbn:
        return
    member_id = input("  Enter member ID: ").strip().upper()
    if not member_id:
        return

    library.return_book(isbn, member_id)


def search_books(library):
    """Prompt user to search for books."""
    print("\n--- Search Books ---")
    query = input("  Search (title or author): ").strip()
    if not query:
        print("  Please enter a search term!")
        return

    results = library.search_books(query)
    if results:
        print(f"\n  Found {len(results)} result(s):")
        for i, book in enumerate(results, 1):
            print(f"  {i}. {book}")
    else:
        print(f"  No books found matching '{query}'.")


def show_member_books(library):
    """Show a specific member's borrowed books."""
    print("\n--- Member's Borrowed Books ---")
    member_id = input("  Enter member ID: ").strip().upper()
    if not member_id:
        return

    member = library.find_member_by_id(member_id)
    if member:
        print(member.show_borrowed())
    else:
        print(f"  Member with ID {member_id} not found!")


def seed_sample_data(library):
    """Add some sample data so the library isn't empty at start."""
    # Add sample books
    sample_books = [
        ("1984", "George Orwell", "978-0451524935"),
        ("To Kill a Mockingbird", "Harper Lee", "978-0061120084"),
        ("The Great Gatsby", "F. Scott Fitzgerald", "978-0743273565"),
        ("Pride and Prejudice", "Jane Austen", "978-0141439518"),
        ("The Hobbit", "J.R.R. Tolkien", "978-0547928227"),
        ("Dune", "Frank Herbert", "978-0441013593"),
        ("Brave New World", "Aldous Huxley", "978-0060850524"),
        ("The Catcher in the Rye", "J.D. Salinger", "978-0316769488"),
    ]

    print("  Loading sample data...")
    for title, author, isbn in sample_books:
        library.add_book(title, author, isbn)

    # Add sample members
    library.register_member("Alice Johnson")
    library.register_member("Bob Smith")
    library.register_member("Carol White")

    print(f"\n  Loaded {len(sample_books)} books and 3 members!")


def main():
    """Main program loop."""
    library = Library("City Central Library")

    print()
    print("Welcome to the Library Management System!")
    print()

    # Ask if user wants sample data
    choice = input("Load sample data? (y/n): ").strip().lower()
    if choice == "y":
        seed_sample_data(library)

    # Main loop
    while True:
        print_menu()

        choice = input("\n  Enter your choice (0-10): ").strip()

        if choice == "1":
            add_book(library)
        elif choice == "2":
            register_member(library)
        elif choice == "3":
            lend_book(library)
        elif choice == "4":
            return_book(library)
        elif choice == "5":
            search_books(library)
        elif choice == "6":
            library.show_all_books()
        elif choice == "7":
            library.show_available_books()
        elif choice == "8":
            library.show_all_members()
        elif choice == "9":
            show_member_books(library)
        elif choice == "10":
            library.show_statistics()
        elif choice == "0":
            print("\n  Thank you for using the Library Management System!")
            print("  Goodbye!")
            break
        else:
            print("\n  Invalid choice! Please enter a number 0-10.")


if __name__ == "__main__":
    main()
