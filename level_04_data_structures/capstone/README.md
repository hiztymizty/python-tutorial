# Level 4 Capstone Project: Contact Book

## Overview

Congratulations on completing all eight lessons and challenges in Level 4! Now it is time to combine everything you learned into a real, practical application.

You will build a **Contact Book** -- a menu-driven program that lets users manage their contacts. Each contact has a name, phone number, and email address. This project uses every data structure concept from Level 4:

- Lists to store multiple contacts
- Dictionaries to store each contact's information (name, phone, email)
- List of dictionaries (nested data) as the main data store
- Loops to iterate through contacts
- The `in` keyword for searching
- `enumerate()` for numbered displays
- `len()` for counting contacts
- String methods for user-friendly input handling

---

## Requirements

Your program (`main.py`) must include these features:

1. **Add a Contact** -- Ask for name, phone number, and email. Store as a dictionary in a list. Do not allow duplicate names (case-insensitive check).
2. **Search by Name** -- Ask for a name and search through all contacts. Show the contact's details if found, or a "not found" message. Support partial matching (e.g., searching "ali" finds "Alice").
3. **Update a Contact** -- Ask for a name, find the contact, then let the user update the phone number, email, or both.
4. **Delete a Contact** -- Ask for a name, confirm deletion, then remove the contact.
5. **List All Contacts** -- Display all contacts in a nicely formatted, numbered list. If there are no contacts, show a helpful message.
6. **Menu-Driven Interface** -- Show a menu of options and keep running until the user chooses to quit.
7. **Data Stored in List of Dicts** -- Each contact is a dictionary with keys: "name", "phone", "email". All contacts are stored in a single list.

---

## How to Complete This Project

1. Open `main.py` in this folder
2. Read the starter code and comments carefully
3. Fill in the missing logic where indicated by comments
4. Run the program and test each feature
5. Make sure invalid inputs do not crash your program

---

## Example Output

```
==========================================
         CONTACT BOOK
==========================================

What would you like to do?
  1. Add a contact
  2. Search for a contact
  3. Update a contact
  4. Delete a contact
  5. List all contacts
  6. Quit

Your choice: 1

--- Add Contact ---
Name: Alice Johnson
Phone: 555-0101
Email: alice@email.com
Contact 'Alice Johnson' added!

What would you like to do?
  1. Add a contact
  2. Search for a contact
  3. Update a contact
  4. Delete a contact
  5. List all contacts
  6. Quit

Your choice: 1

--- Add Contact ---
Name: Bob Smith
Phone: 555-0102
Email: bob@email.com
Contact 'Bob Smith' added!

What would you like to do?
  1. Add a contact
  2. Search for a contact
  3. Update a contact
  4. Delete a contact
  5. List all contacts
  6. Quit

Your choice: 5

--- All Contacts (2) ---
  1. Alice Johnson | Phone: 555-0101 | Email: alice@email.com
  2. Bob Smith | Phone: 555-0102 | Email: bob@email.com

What would you like to do?
  1. Add a contact
  2. Search for a contact
  3. Update a contact
  4. Delete a contact
  5. List all contacts
  6. Quit

Your choice: 2

--- Search ---
Enter name to search: ali
Found 1 match(es):
  Alice Johnson | Phone: 555-0101 | Email: alice@email.com

What would you like to do?
  1. Add a contact
  2. Search for a contact
  3. Update a contact
  4. Delete a contact
  5. List all contacts
  6. Quit

Your choice: 3

--- Update Contact ---
Enter name to update: Alice Johnson
Current info: Phone: 555-0101 | Email: alice@email.com
New phone (press Enter to keep current): 555-9999
New email (press Enter to keep current):
Contact updated!

What would you like to do?
  1. Add a contact
  2. Search for a contact
  3. Update a contact
  4. Delete a contact
  5. List all contacts
  6. Quit

Your choice: 4

--- Delete Contact ---
Enter name to delete: Bob Smith
Are you sure you want to delete Bob Smith? (yes/no): yes
Contact 'Bob Smith' deleted!

What would you like to do?
  1. Add a contact
  2. Search for a contact
  3. Update a contact
  4. Delete a contact
  5. List all contacts
  6. Quit

Your choice: 6

Thanks for using Contact Book! Goodbye!
==========================================
```

---

## Stretch Goals (Optional)

- Add input validation for phone numbers (must contain only digits and dashes) and emails (must contain @)
- Add a "sort contacts" option (by name or by email)
- Add an "export" feature that prints all contacts in a copy-paste-friendly format
- Add categories/groups (e.g., "Family", "Work", "Friends") using an extra key in each contact dictionary
- Add a "favorites" feature that marks certain contacts as favorites and shows them first

---

Good luck, and have fun building your first data-driven application!
