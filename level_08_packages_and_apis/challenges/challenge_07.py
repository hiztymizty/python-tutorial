# ============================================
# Level 8 - Challenge 7: Date Calculator
# ============================================
# Difficulty: Intermediate
#
# YOUR MISSION:
# Build a date utility toolkit with multiple features:
# 1. Calculate days between two dates
# 2. Format dates in different styles
# 3. Find upcoming events
# 4. Generate a simple calendar
#
# Requirements:
# - Use datetime, date, timedelta
# - Handle invalid input gracefully
# - Format output nicely
# ============================================

from datetime import datetime, date, timedelta


def days_between(date_str1, date_str2, fmt="%Y-%m-%d"):
    """
    TODO: Calculate the number of days between two date strings.

    Parameters:
        date_str1: First date as a string (e.g., "2025-01-01")
        date_str2: Second date as a string (e.g., "2025-12-31")
        fmt: The format of the date strings (default: "%Y-%m-%d")

    Returns:
        The number of days between the two dates (always positive).
        Return None if the dates can't be parsed.

    Example:
        days_between("2025-01-01", "2025-01-31") --> 30
    """
    # YOUR CODE HERE
    pass


def format_date_styles(date_str, input_fmt="%Y-%m-%d"):
    """
    TODO: Take a date string and return it formatted in multiple styles.

    Return a dictionary with these formats:
        "iso":       "2025-04-02"
        "us":        "04/02/2025"
        "european":  "02/04/2025"
        "long":      "April 02, 2025"
        "friendly":  "Wednesday, April 02, 2025"
        "short":     "Apr 2, 2025"
        "timestamp": "2025-04-02T00:00:00"

    Return None if the date can't be parsed.
    """
    # YOUR CODE HERE
    pass


def days_until_events(events):
    """
    TODO: Given a dict of {event_name: "YYYY-MM-DD"}, calculate
    how many days until each event.

    If an event is in the past, show "X days ago".
    If an event is today, show "TODAY!"

    Return a list of tuples: [(event_name, days, status_string), ...]
    sorted by days remaining (soonest first).

    Example:
        events = {"New Year": "2027-01-01", "Christmas": "2026-12-25"}
        Result: [("Christmas", 268, "in 268 days"), ("New Year", 275, "in 275 days")]
    """
    # YOUR CODE HERE
    pass


def generate_month_calendar(year, month):
    """
    TODO: Generate a simple text calendar for a given month.

    Print something like:
        ====== April 2026 ======
        Mon Tue Wed Thu Fri Sat Sun
                  1   2   3   4   5
          6   7   8   9  10  11  12
         13  14  15  16  17  18  19
         20  21  22  23  24  25  26
         27  28  29  30

    Hint:
    - Find what weekday the 1st falls on (date(year, month, 1).weekday())
    - Use timedelta to iterate through days
    - Monday = 0, Sunday = 6

    BONUS: Highlight today's date with brackets [2]
    """
    # YOUR CODE HERE
    pass


def find_weekday_dates(year, month, target_weekday):
    """
    BONUS TODO: Find all dates in a month that fall on a specific weekday.

    Parameters:
        year: The year (e.g., 2026)
        month: The month (e.g., 4 for April)
        target_weekday: 0=Monday through 6=Sunday

    Returns:
        A list of date objects.

    Example:
        find_weekday_dates(2026, 4, 4)  --> all Fridays in April 2026
    """
    # YOUR CODE HERE
    pass


# --- Main Program ---
if __name__ == "__main__":
    print("=" * 55)
    print("Challenge 7: Date Calculator")
    print("=" * 55)

    # Task 1: Days between dates
    print("\n--- Task 1: Days Between Dates ---")
    test_pairs = [
        ("2025-01-01", "2025-12-31"),
        ("2026-04-02", "2027-01-01"),
        ("2020-03-15", "2026-04-02"),
    ]
    for d1, d2 in test_pairs:
        result = days_between(d1, d2)
        if result is not None:
            print(f"  {d1} to {d2} = {result} days")
    print()

    # Task 2: Format dates
    print("--- Task 2: Date Formatting ---")
    styles = format_date_styles("2026-04-02")
    if styles:
        for style, formatted in styles.items():
            print(f"  {style:12s}: {formatted}")
    print()

    # Task 3: Days until events
    print("--- Task 3: Upcoming Events ---")
    events = {
        "New Year 2027": "2027-01-01",
        "Christmas 2026": "2026-12-25",
        "Halloween 2026": "2026-10-31",
        "Summer Solstice": "2026-06-21",
        "New Year 2026": "2026-01-01",   # In the past
    }
    results = days_until_events(events)
    if results:
        for name, days, status in results:
            print(f"  {name:20s} {status}")
    print()

    # Task 4: Monthly calendar
    print("--- Task 4: Monthly Calendar ---")
    generate_month_calendar(2026, 4)
    print()

    # BONUS: Find specific weekdays
    print("--- BONUS: All Fridays in April 2026 ---")
    fridays = find_weekday_dates(2026, 4, 4)   # 4 = Friday
    if fridays:
        for d in fridays:
            print(f"  {d.strftime('%A, %B %d, %Y')}")

    print("\nChallenge complete!")


# ============================================
# EXPECTED OUTPUT (approximate):
# ============================================
# --- Task 1: Days Between Dates ---
#   2025-01-01 to 2025-12-31 = 364 days
#   2026-04-02 to 2027-01-01 = 274 days
#   2020-03-15 to 2026-04-02 = 2210 days
#
# --- Task 2: Date Formatting ---
#   iso         : 2026-04-02
#   us          : 04/02/2026
#   european    : 02/04/2026
#   long        : April 02, 2026
#   friendly    : Thursday, April 02, 2026
#   short       : Apr 2, 2026
#   timestamp   : 2026-04-02T00:00:00
#
# --- Task 4: Monthly Calendar ---
#   ====== April 2026 ======
#   Mon Tue Wed Thu Fri Sat Sun
#             1   2   3   4   5
#     6   7   8   9  10  11  12
#    ...
# ============================================
