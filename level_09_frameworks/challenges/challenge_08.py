# ============================================
# Level 9 - Challenge 8: Web Scraping Quotes
# ============================================
# Scrape quotes from a practice website.
#
# Skills tested:
# - Making HTTP requests
# - Parsing HTML with BeautifulSoup
# - Finding elements (.find(), .find_all(), .select())
# - Extracting text and attributes
# - Scraping multiple pages
# ============================================

# INSTRUCTIONS:
# Scrape data from http://quotes.toscrape.com
# Complete each function below.
#
# Install: pip install beautifulsoup4 requests
# Run: python challenge_08.py

import requests
from bs4 import BeautifulSoup
import time


BASE_URL = "http://quotes.toscrape.com"


def task_1_get_page_title():
    """
    Task 1: Fetch the homepage and return the page title text.
    Expected: "Quotes to Scrape"
    """
    # YOUR CODE HERE
    # Hint: soup.title.text
    pass


def task_2_first_quote():
    """
    Task 2: Return the text of the FIRST quote on the homepage.
    Return just the quote text (including the surrounding quotes).
    """
    # YOUR CODE HERE
    # Hint: find the first <span class="text">
    pass


def task_3_all_quotes_page_one():
    """
    Task 3: Return a list of ALL quotes on the first page.
    Each item should be a dict: {"text": "...", "author": "..."}
    """
    # YOUR CODE HERE
    # Hint: find_all("div", class_="quote") then extract text and author
    pass


def task_4_unique_authors():
    """
    Task 4: Return a sorted list of UNIQUE author names from page 1.
    """
    # YOUR CODE HERE
    # Hint: Use a set to collect unique names
    pass


def task_5_quotes_with_tags():
    """
    Task 5: Return all quotes from page 1, each with their tags.
    Format: [{"text": "...", "author": "...", "tags": ["tag1", "tag2"]}, ...]
    """
    # YOUR CODE HERE
    # Hint: find_all("a", class_="tag") within each quote div
    pass


def task_6_scrape_multiple_pages(num_pages=3):
    """
    Task 6: Scrape quotes from the first num_pages pages.
    Return a list of all quotes (same format as task 5).
    Remember to be polite -- add a 1-second delay between requests!
    """
    # YOUR CODE HERE
    # Hint: Loop through pages, URL pattern is /page/1/, /page/2/, etc.
    # Hint: time.sleep(1) between requests
    pass


def task_7_most_common_tag():
    """
    Task 7: Scrape the first 3 pages and find the most common tag.
    Return a tuple: (tag_name, count)
    Example: ("love", 15)
    """
    # YOUR CODE HERE
    # Hint: Use a dictionary or collections.Counter to count tags
    pass


def task_8_author_born_info(author_name="Albert Einstein"):
    """
    Task 8: Find the given author's page and return their birth info.
    Return a dict: {"name": "...", "born_date": "...", "born_location": "..."}

    Steps:
    1. Go to the homepage
    2. Find the author's "about" link
    3. Visit the author's page
    4. Extract birth date and location
    """
    # YOUR CODE HERE
    # Hint: The author link is inside each quote div
    # Hint: It's a relative URL like /author/Albert-Einstein
    pass


# ---- Test Runner ----
if __name__ == "__main__":
    print("=" * 50)
    print("CHALLENGE 8: Web Scraping Quotes")
    print("=" * 50)

    passed = 0
    total = 8

    # Task 1
    try:
        title = task_1_get_page_title()
        if title and "Quotes to Scrape" in title:
            print(f"[x] Task 1: Page title -- PASSED: '{title}'")
            passed += 1
        else:
            print(f"[ ] Task 1: Page title -- FAILED (got: {title})")
    except Exception as e:
        print(f"[ ] Task 1: Page title -- ERROR: {e}")

    # Task 2
    try:
        quote = task_2_first_quote()
        if quote and len(quote) > 10:
            print(f"[x] Task 2: First quote -- PASSED: {quote[:60]}...")
            passed += 1
        else:
            print(f"[ ] Task 2: First quote -- FAILED")
    except Exception as e:
        print(f"[ ] Task 2: First quote -- ERROR: {e}")

    # Task 3
    try:
        quotes = task_3_all_quotes_page_one()
        if quotes and len(quotes) == 10 and "text" in quotes[0] and "author" in quotes[0]:
            print(f"[x] Task 3: All quotes -- PASSED ({len(quotes)} quotes)")
            passed += 1
        else:
            print(f"[ ] Task 3: All quotes -- FAILED (got {len(quotes) if quotes else 0})")
    except Exception as e:
        print(f"[ ] Task 3: All quotes -- ERROR: {e}")

    # Task 4
    try:
        authors = task_4_unique_authors()
        if authors and len(authors) > 0 and isinstance(authors, list):
            print(f"[x] Task 4: Unique authors -- PASSED ({len(authors)} authors)")
            passed += 1
        else:
            print(f"[ ] Task 4: Unique authors -- FAILED")
    except Exception as e:
        print(f"[ ] Task 4: Unique authors -- ERROR: {e}")

    # Task 5
    try:
        quotes = task_5_quotes_with_tags()
        if (quotes and len(quotes) == 10
                and "tags" in quotes[0]
                and isinstance(quotes[0]["tags"], list)):
            print(f"[x] Task 5: Quotes with tags -- PASSED")
            passed += 1
        else:
            print(f"[ ] Task 5: Quotes with tags -- FAILED")
    except Exception as e:
        print(f"[ ] Task 5: Quotes with tags -- ERROR: {e}")

    # Task 6
    try:
        quotes = task_6_scrape_multiple_pages(3)
        if quotes and len(quotes) == 30:
            print(f"[x] Task 6: Multiple pages -- PASSED ({len(quotes)} quotes)")
            passed += 1
        else:
            print(f"[ ] Task 6: Multiple pages -- FAILED (expected 30, got {len(quotes) if quotes else 0})")
    except Exception as e:
        print(f"[ ] Task 6: Multiple pages -- ERROR: {e}")

    # Task 7
    try:
        result = task_7_most_common_tag()
        if result and isinstance(result, tuple) and len(result) == 2:
            print(f"[x] Task 7: Most common tag -- PASSED: '{result[0]}' ({result[1]} times)")
            passed += 1
        else:
            print(f"[ ] Task 7: Most common tag -- FAILED (got {result})")
    except Exception as e:
        print(f"[ ] Task 7: Most common tag -- ERROR: {e}")

    # Task 8
    try:
        info = task_8_author_born_info("Albert Einstein")
        if (info and "born_date" in info and "born_location" in info
                and "March" in info["born_date"]):
            print(f"[x] Task 8: Author info -- PASSED: born {info['born_date']}")
            passed += 1
        else:
            print(f"[ ] Task 8: Author info -- FAILED (got {info})")
    except Exception as e:
        print(f"[ ] Task 8: Author info -- ERROR: {e}")

    print(f"\nScore: {passed}/{total}")
