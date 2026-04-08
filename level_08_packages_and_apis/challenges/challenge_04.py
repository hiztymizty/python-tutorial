# ============================================
# Level 8 - Challenge 4: Parse and Pretty-Print JSON
# ============================================
# Difficulty: Intermediate
#
# YOUR MISSION:
# Work with JSON data: parse it, navigate it, transform it,
# and save it to a file with pretty formatting.
#
# Requirements:
# 1. Parse the raw JSON string below into Python objects
# 2. Extract and print specific information
# 3. Transform the data (add/modify fields)
# 4. Save the result to a pretty-printed JSON file
# 5. Load it back and verify
#
# BONUS: Handle malformed JSON gracefully
# ============================================

import json
import os


# Here's your raw JSON data (pretend this came from an API):
RAW_JSON = '''
{
    "company": "TechCorp",
    "founded": 2015,
    "active": true,
    "departments": [
        {
            "name": "Engineering",
            "head": "Alice Johnson",
            "employees": [
                {"name": "Bob Smith", "role": "Backend Dev", "years": 3},
                {"name": "Carol White", "role": "Frontend Dev", "years": 2},
                {"name": "Dave Brown", "role": "DevOps", "years": 5}
            ]
        },
        {
            "name": "Marketing",
            "head": "Eve Davis",
            "employees": [
                {"name": "Frank Miller", "role": "Content Writer", "years": 1},
                {"name": "Grace Lee", "role": "SEO Specialist", "years": 4}
            ]
        },
        {
            "name": "Sales",
            "head": "Hank Wilson",
            "employees": [
                {"name": "Ivy Chen", "role": "Account Manager", "years": 2},
                {"name": "Jack Taylor", "role": "Sales Rep", "years": 1},
                {"name": "Karen Moore", "role": "Sales Rep", "years": 3}
            ]
        }
    ],
    "address": null
}
'''


def task_1_parse_json(raw_json):
    """
    TODO: Parse the raw JSON string into a Python dictionary.
    Return the parsed dictionary.
    Handle json.JSONDecodeError if the JSON is invalid.
    """
    # YOUR CODE HERE
    pass


def task_2_extract_info(data):
    """
    TODO: Extract and print the following information:
    1. Company name
    2. Number of departments
    3. Name of each department head
    4. Total number of employees across ALL departments
    5. The employee with the most years of experience
    """
    # YOUR CODE HERE
    pass


def task_3_transform_data(data):
    """
    TODO: Transform the data:
    1. Add an "employee_count" field to each department
    2. Add an "avg_years" field to each department (average years)
    3. Add a "total_employees" field to the top-level company data
    4. Set the "address" to "123 Tech Street, Silicon Valley"
    Return the modified data.
    """
    # YOUR CODE HERE
    pass


def task_4_save_to_file(data, filename="company_data.json"):
    """
    TODO: Save the data to a JSON file with:
    - indent=4 for pretty printing
    - sort_keys=True for alphabetical keys
    Print a confirmation message.
    """
    # YOUR CODE HERE
    pass


def task_5_load_and_verify(filename="company_data.json"):
    """
    TODO: Load the JSON file back into Python and verify:
    1. Print the type of the loaded data
    2. Print the company name
    3. Print the total_employees count
    4. Clean up (delete the file)
    """
    # YOUR CODE HERE
    pass


def bonus_handle_bad_json():
    """
    BONUS TODO: Try to parse these malformed JSON strings.
    Handle each error and print a helpful message.
    """
    bad_examples = [
        "{'name': 'Alice'}",           # Single quotes
        '{"name": "Alice",}',          # Trailing comma
        '{name: "Alice"}',             # Unquoted key
        '{"age": undefined}',          # undefined (not valid JSON)
        'not json at all',             # Not JSON
    ]

    for i, bad_json in enumerate(bad_examples, 1):
        print(f"  Example {i}: {bad_json[:40]}...")
        # YOUR CODE HERE: try to parse, catch error, print message
        pass


# --- Main Program ---
if __name__ == "__main__":
    print("=" * 55)
    print("Challenge 4: JSON Parsing and Pretty-Printing")
    print("=" * 55)

    print("\n--- Task 1: Parse JSON ---")
    data = task_1_parse_json(RAW_JSON)

    if data:
        print("\n--- Task 2: Extract Information ---")
        task_2_extract_info(data)

        print("\n--- Task 3: Transform Data ---")
        data = task_3_transform_data(data)

        print("\n--- Task 4: Save to File ---")
        task_4_save_to_file(data)

        print("\n--- Task 5: Load and Verify ---")
        task_5_load_and_verify()

    print("\n--- BONUS: Handle Bad JSON ---")
    bonus_handle_bad_json()

    print("\nChallenge complete! Check your solutions above.")


# ============================================
# EXPECTED OUTPUT (approximate):
# ============================================
# --- Task 1: Parse JSON ---
# Parsed successfully! Type: <class 'dict'>
#
# --- Task 2: Extract Information ---
# Company: TechCorp
# Departments: 3
# Department heads: Alice Johnson, Eve Davis, Hank Wilson
# Total employees: 8
# Most experienced: Dave Brown (5 years)
#
# --- Task 3: Transform Data ---
# Engineering: 3 employees, avg 3.3 years
# Marketing: 2 employees, avg 2.5 years
# Sales: 3 employees, avg 2.0 years
# Total employees: 8
#
# --- Task 4: Save to File ---
# Saved to company_data.json (pretty-printed)
#
# --- Task 5: Load and Verify ---
# Loaded type: <class 'dict'>
# Company: TechCorp
# Total employees: 8
# File cleaned up.
# ============================================
