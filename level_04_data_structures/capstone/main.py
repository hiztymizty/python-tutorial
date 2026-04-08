# ============================================
# Level 4 Capstone: Contact Book
# ============================================
# This program manages a list of contacts using all the
# data structure skills from Level 4:
#   - Lists to store all contacts
#   - Dictionaries for each contact (name, phone, email)
#   - Nested data: a list of dictionaries
#   - "in" keyword for searching
#   - enumerate() for numbered displays
#   - len() for counting
#   - Loops and conditionals for the menu
#
# Instructions:
#   Run this program and try all the menu options!
#   Read through the code to understand how it works.
# ============================================


# --- DATA STORAGE ---
# All contacts are stored here: a list of dictionaries.
# Each dictionary has keys: "name", "phone", "email"
# Example:
#   [{"name": "Alice", "phone": "555-0101", "email": "alice@email.com"}, ...]

contacts = []


# --- HELPER FUNCTIONS ---
# Each menu option gets its own function to keep the code
# organized. Think of functions as "mini-programs" inside
# your program (we'll cover them in depth in Level 5!).

def show_menu():
    """Display the main menu options."""
    print("\nWhat would you like to do?")
    print("  1. Add a contact")
    print("  2. Search for a contact")
    print("  3. Update a contact")
    print("  4. Delete a contact")
    print("  5. List all contacts")
    print("  6. Quit")


def find_contact_by_name(name):
    """Find a contact by exact name (case-insensitive).

    Returns the contact dictionary if found, or None if not found.
    """
    for contact in contacts:
        if contact["name"].lower() == name.lower():
            return contact
    return None


def display_contact(contact):
    """Print one contact's info in a nice format."""
    print(f"  {contact['name']} | Phone: {contact['phone']} | Email: {contact['email']}")


# --- FEATURE 1: ADD A CONTACT ---

def add_contact():
    """Ask for contact details and add to the contacts list."""
    print("\n--- Add Contact ---")

    name = input("Name: ").strip()

    # Don't allow empty names
    if not name:
        print("Name cannot be empty!")
        return

    # Check if contact already exists
    if find_contact_by_name(name) is not None:
        print(f"A contact named '{name}' already exists!")
        return

    phone = input("Phone: ").strip()
    email = input("Email: ").strip()

    # Create a new contact dictionary and add it to the list
    new_contact = {
        "name": name,
        "phone": phone,
        "email": email,
    }
    contacts.append(new_contact)

    print(f"Contact '{name}' added!")


# --- FEATURE 2: SEARCH FOR A CONTACT ---

def search_contact():
    """Search for contacts by name (supports partial matching)."""
    print("\n--- Search ---")

    search_term = input("Enter name to search: ").strip()

    if not search_term:
        print("Please enter a search term!")
        return

    # Find all contacts whose name contains the search term
    # (case-insensitive)
    results = []
    for contact in contacts:
        if search_term.lower() in contact["name"].lower():
            results.append(contact)

    if len(results) == 0:
        print(f"No contacts found matching '{search_term}'.")
    else:
        print(f"Found {len(results)} match(es):")
        for contact in results:
            display_contact(contact)


# --- FEATURE 3: UPDATE A CONTACT ---

def update_contact():
    """Find a contact by name and update their phone/email."""
    print("\n--- Update Contact ---")

    name = input("Enter name to update: ").strip()
    contact = find_contact_by_name(name)

    if contact is None:
        print(f"No contact found with name '{name}'.")
        return

    print(f"Current info: Phone: {contact['phone']} | Email: {contact['email']}")

    # Ask for new values -- pressing Enter keeps the current value
    new_phone = input("New phone (press Enter to keep current): ").strip()
    new_email = input("New email (press Enter to keep current): ").strip()

    # Only update if the user typed something
    if new_phone:
        contact["phone"] = new_phone
    if new_email:
        contact["email"] = new_email

    print("Contact updated!")


# --- FEATURE 4: DELETE A CONTACT ---

def delete_contact():
    """Find a contact by name and delete them after confirmation."""
    print("\n--- Delete Contact ---")

    name = input("Enter name to delete: ").strip()
    contact = find_contact_by_name(name)

    if contact is None:
        print(f"No contact found with name '{name}'.")
        return

    # Ask for confirmation before deleting
    confirm = input(f"Are you sure you want to delete {contact['name']}? (yes/no): ").strip().lower()

    if confirm == "yes":
        contacts.remove(contact)
        print(f"Contact '{contact['name']}' deleted!")
    else:
        print("Deletion cancelled.")


# --- FEATURE 5: LIST ALL CONTACTS ---

def list_contacts():
    """Display all contacts in a numbered list."""
    print()

    if len(contacts) == 0:
        print("Your contact book is empty. Add some contacts first!")
        return

    print(f"--- All Contacts ({len(contacts)}) ---")

    # Use enumerate to number the contacts starting at 1
    for number, contact in enumerate(contacts, start=1):
        print(f"  {number}. {contact['name']} | Phone: {contact['phone']} | Email: {contact['email']}")


# --- MAIN PROGRAM LOOP ---

def main():
    """Run the Contact Book application."""
    print("=" * 42)
    print("           CONTACT BOOK")
    print("=" * 42)

    # Add some sample contacts so you can test right away
    # (Remove these lines if you want to start with an empty book!)
    contacts.append({"name": "Alice Johnson", "phone": "555-0101", "email": "alice@email.com"})
    contacts.append({"name": "Bob Smith", "phone": "555-0102", "email": "bob@email.com"})
    contacts.append({"name": "Charlie Brown", "phone": "555-0103", "email": "charlie@email.com"})

    while True:
        show_menu()
        choice = input("\nYour choice: ").strip()

        if choice == "1":
            add_contact()
        elif choice == "2":
            search_contact()
        elif choice == "3":
            update_contact()
        elif choice == "4":
            delete_contact()
        elif choice == "5":
            list_contacts()
        elif choice == "6":
            print(f"\nThanks for using Contact Book! Goodbye!")
            print("=" * 42)
            break
        else:
            print("Invalid choice! Please enter a number from 1 to 6.")


# --- START THE PROGRAM ---
# This runs the main function when you execute this file.
# (We'll learn more about this pattern in Level 5!)

main()
