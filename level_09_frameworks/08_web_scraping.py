# ============================================
# Level 9 - Lesson 8: Web Scraping
# ============================================
# Real-life analogy: Imagine reading a newspaper and cutting
# out specific articles, prices, or headlines to paste into
# your own notebook. That's web scraping!
#
# You tell Python: "Go to this website, find the headlines,
# and bring them back to me." Python visits the page, reads
# the HTML, and extracts exactly what you asked for.
#
# Web scraping = automatically extracting data from websites.
#
# What you'll learn:
# - What web scraping is and when to use it
# - Making HTTP requests to web pages
# - Parsing HTML with BeautifulSoup
# - Finding elements: .find(), .find_all(), .select()
# - Extracting text and attributes
# - Ethical scraping: robots.txt, rate limiting
# ============================================

# NOTE: To run this file:
#   1. Install: pip install beautifulsoup4 requests
#   2. Run:     python 08_web_scraping.py
#   3. You need an internet connection for the live examples.

import requests
from bs4 import BeautifulSoup
import time


# --- THE CODE ---

# ---- Step 1: Making a Request to a Web Page ----
# Before we can scrape, we need to download the page.
# The `requests` library fetches web pages just like your browser does.

print("=== Step 1: Fetching a Web Page ===")

url = "http://quotes.toscrape.com"  # A practice site made for scraping!
response = requests.get(url)

print(f"  URL: {url}")
print(f"  Status code: {response.status_code}")  # 200 = success
print(f"  Content length: {len(response.text)} characters")
print()

# response.status_code = 200 means the page loaded successfully.
# response.text contains the raw HTML of the page.
#
# Let's peek at the first 500 characters of HTML:
print("  First 500 characters of HTML:")
print("  " + response.text[:500].replace("\n", "\n  "))
print("  ...")
print()

# That's what a web page looks like under the hood -- HTML tags
# everywhere! Now we need to make sense of it.


# ---- Step 2: Parsing HTML with BeautifulSoup ----
# BeautifulSoup takes messy HTML and turns it into a searchable tree.
# Think of it as organizing that newspaper into neat, labeled sections.

soup = BeautifulSoup(response.text, "html.parser")

# "html.parser" is the built-in Python HTML parser. It works great
# for most websites. Other options exist (lxml, html5lib) but
# html.parser needs no extra installation.

print("=== Step 2: BeautifulSoup Created ===")
print(f"  Page title: {soup.title.text}")
print()

# soup.title finds the <title> tag
# .text extracts just the text inside the tag (no HTML)


# ---- Step 3: Finding Elements with .find() ----
# .find() returns the FIRST element that matches.

print("=== Step 3: .find() -- First Match ===")

# Find the first quote on the page
first_quote_div = soup.find("div", class_="quote")

# Inside that div, find the text and author
quote_text = first_quote_div.find("span", class_="text").text
quote_author = first_quote_div.find("small", class_="author").text

print(f"  First quote: {quote_text}")
print(f"  Author: {quote_author}")
print()

# Breaking down: soup.find("div", class_="quote")
#   "div"          -> Look for a <div> tag
#   class_="quote" -> That has class="quote"
#
# Note: We use class_ (with underscore) because "class" is a
# reserved word in Python. BeautifulSoup handles this gracefully.


# ---- Step 4: Finding Multiple Elements with .find_all() ----
# .find_all() returns ALL matching elements as a list.

print("=== Step 4: .find_all() -- All Matches ===")

all_quotes = soup.find_all("div", class_="quote")
print(f"  Found {len(all_quotes)} quotes on this page:")
print()

for i, quote_div in enumerate(all_quotes, 1):
    text = quote_div.find("span", class_="text").text
    author = quote_div.find("small", class_="author").text
    tags = [tag.text for tag in quote_div.find_all("a", class_="tag")]

    print(f"  {i}. {text}")
    print(f"     -- {author}")
    print(f"     Tags: {', '.join(tags)}")
    print()

# .find_all() is the workhorse of web scraping.
# It returns a list, so you can loop through it.


# ---- Step 5: CSS Selectors with .select() ----
# If you know CSS selectors (from web development), .select()
# lets you use them directly. Very powerful!

print("=== Step 5: .select() -- CSS Selectors ===")

# Select all author names using a CSS selector
authors = soup.select("small.author")
unique_authors = set(a.text for a in authors)
print(f"  Authors on this page: {', '.join(sorted(unique_authors))}")
print()

# CSS selector syntax (quick reference):
#   "div"            -> All <div> tags
#   ".quote"         -> All elements with class="quote"
#   "#main"          -> The element with id="main"
#   "div.quote"      -> <div> tags with class="quote"
#   "div span"       -> <span> tags INSIDE <div> tags
#   "a[href]"        -> <a> tags that have an href attribute

# Select using nested selectors
print("  Top tags on the page:")
tags = soup.select("div.tags-box a.tag")
if tags:
    for tag in tags[:10]:
        print(f"    - {tag.text}")
else:
    # Fallback: get tags from quotes
    all_tags = soup.select("a.tag")
    unique_tags = set(t.text for t in all_tags)
    for tag in sorted(unique_tags)[:10]:
        print(f"    - {tag}")
print()


# ---- Step 6: Extracting Attributes ----
# HTML tags have attributes like href, src, class, etc.
# You can extract them using square brackets.

print("=== Step 6: Extracting Attributes ===")

# Get all links on the page
links = soup.find_all("a")
print(f"  Found {len(links)} links on the page. First 5:")
for link in links[:5]:
    href = link.get("href", "No href")  # .get() is safe (no KeyError)
    text = link.text.strip()
    print(f"    Text: '{text}' -> href: '{href}'")
print()

# link["href"]      -> Get the href attribute (raises KeyError if missing)
# link.get("href")  -> Get the href attribute (returns None if missing)
# link.text         -> Get the text content
# link.text.strip() -> Get the text content with whitespace removed


# ---- Step 7: Scraping Multiple Pages ----
# Many websites have pagination (Page 1, Page 2, ...).
# You can scrape all pages in a loop.

print("=== Step 7: Scraping Multiple Pages ===")

all_scraped_quotes = []

# We'll scrape just 3 pages to be polite
for page_num in range(1, 4):
    page_url = f"http://quotes.toscrape.com/page/{page_num}/"
    print(f"  Fetching page {page_num}... ", end="")

    page_response = requests.get(page_url)
    page_soup = BeautifulSoup(page_response.text, "html.parser")

    page_quotes = page_soup.find_all("div", class_="quote")
    print(f"found {len(page_quotes)} quotes")

    for q in page_quotes:
        all_scraped_quotes.append({
            "text": q.find("span", class_="text").text,
            "author": q.find("small", class_="author").text,
        })

    # BE POLITE: Wait between requests!
    time.sleep(1)

print(f"\n  Total quotes scraped from 3 pages: {len(all_scraped_quotes)}")
print(f"  Sample: {all_scraped_quotes[0]['text'][:60]}...")
print(f"          -- {all_scraped_quotes[0]['author']}")
print()

# IMPORTANT: time.sleep(1) adds a 1-second pause between requests.
# Without it, you'd hammer the server with rapid-fire requests,
# which is rude and might get your IP banned.


# ---- Step 8: Ethical Scraping ----
#
# Web scraping is powerful, but with power comes responsibility!
#
# RULES OF ETHICAL SCRAPING:
#
# 1. CHECK robots.txt FIRST
#    Every website has a robots.txt file that says what you can
#    and can't scrape. Check it at: https://example.com/robots.txt
#
#    Example robots.txt:
#      User-agent: *
#      Disallow: /private/     <- Don't scrape this!
#      Allow: /public/         <- This is OK to scrape
#
# 2. RATE LIMITING
#    Add delays between requests (time.sleep(1) or more).
#    Don't send 1000 requests per second -- that's a DDoS attack!
#
# 3. RESPECT Terms of Service
#    Some websites explicitly forbid scraping in their ToS.
#    Read before you scrape.
#
# 4. IDENTIFY YOURSELF
#    Set a User-Agent header so the website knows who you are:
#    headers = {"User-Agent": "MyBot/1.0 (learning; contact@email.com)"}
#    requests.get(url, headers=headers)
#
# 5. USE APIs WHEN AVAILABLE
#    If a website has an API, use it instead of scraping.
#    APIs are designed for programmatic access. Scraping is a last resort.
#
# 6. DON'T SCRAPE PERSONAL DATA
#    Scraping emails, phone numbers, or personal info is often illegal.
#
# 7. CACHE RESULTS
#    Don't re-scrape the same page repeatedly. Save your results!

print("=== Step 8: Checking robots.txt ===")
robots_url = "http://quotes.toscrape.com/robots.txt"
robots_response = requests.get(robots_url)
print(f"  robots.txt for {url}:")
print("  " + robots_response.text.strip().replace("\n", "\n  "))
print()


# ---- Step 9: A Complete Scraping Example ----
# Let's put it all together: scrape quotes and save to a structured format.

print("=== Step 9: Complete Example -- Author Pages ===")

# Scrape the first page and get unique authors
main_response = requests.get("http://quotes.toscrape.com")
main_soup = BeautifulSoup(main_response.text, "html.parser")

# Get the first 3 authors and their about-page links
author_links = []
seen_authors = set()

for quote_div in main_soup.find_all("div", class_="quote"):
    author_name = quote_div.find("small", class_="author").text
    if author_name not in seen_authors:
        seen_authors.add(author_name)
        # The about link is a relative URL
        about_link = quote_div.find("a")
        if about_link:
            href = about_link.get("href", "")
            if "/author/" in href:
                author_links.append((author_name, "http://quotes.toscrape.com" + href))

    if len(author_links) >= 3:
        break

# Visit each author's page and get their bio
for name, link in author_links:
    print(f"  Author: {name}")
    print(f"  URL: {link}")

    time.sleep(1)  # Be polite!
    author_response = requests.get(link)
    author_soup = BeautifulSoup(author_response.text, "html.parser")

    born_date = author_soup.find("span", class_="author-born-date")
    born_location = author_soup.find("span", class_="author-born-location")
    bio = author_soup.find("div", class_="author-description")

    if born_date:
        print(f"  Born: {born_date.text} {born_location.text if born_location else ''}")
    if bio:
        bio_text = bio.text.strip()
        print(f"  Bio: {bio_text[:150]}...")
    print()


# --- WHAT JUST HAPPENED? ---
#
# We learned to extract data from websites using Python:
#
# 1. FETCH THE PAGE
#    response = requests.get(url)
#    html = response.text
#
# 2. PARSE THE HTML
#    soup = BeautifulSoup(html, "html.parser")
#
# 3. FIND ELEMENTS
#    soup.find("tag", class_="class")       -> First match
#    soup.find_all("tag", class_="class")   -> All matches
#    soup.select("css.selector")            -> CSS selector
#
# 4. EXTRACT DATA
#    element.text          -> Text content
#    element["attribute"]  -> HTML attribute (e.g., href)
#    element.get("attr")   -> Safe attribute access
#
# 5. BE ETHICAL
#    Check robots.txt, add delays, respect ToS, use APIs when possible.

# --- KEY TAKEAWAYS ---
# 1. Web scraping extracts data from websites automatically.
# 2. requests.get(url) downloads a web page.
# 3. BeautifulSoup parses HTML into a searchable structure.
# 4. .find() gets the first match; .find_all() gets all matches.
# 5. .select() uses CSS selectors for powerful element finding.
# 6. .text gets text content; ["href"] or .get("href") gets attributes.
# 7. Always be ethical: check robots.txt, add delays, respect ToS.
# 8. Use APIs when available -- scraping is a last resort.

# --- TRY IT YOURSELF ---
# 1. Scrape all quotes from all pages of http://quotes.toscrape.com
#    (hint: check if there's a "Next" button).
# 2. Count how many quotes each author has on the site.
# 3. Find the most common tags across all quotes.
# 4. Scrape the author bios and save them to a JSON file.
# 5. Try scraping http://books.toscrape.com -- extract book titles,
#    prices, and ratings from the first few pages.
