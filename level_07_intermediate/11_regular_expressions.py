# ============================================
# Level 7 - Lesson 11: Regular Expressions
# ============================================
# Real-life analogy: A SUPER-POWERED SEARCH BAR.
#
# You know the "Find" feature in a text editor (Ctrl+F)? It finds
# exact text. But what if you want to find "any phone number" or
# "any email address" — without knowing the exact text?
#
# Regular expressions (regex) let you describe PATTERNS instead of
# exact text. It's like telling a search bar: "Find me anything that
# looks like a phone number" — and it finds ALL of them.
#
# What you'll learn:
# - What regex is and when to use it
# - import re and key functions: search, findall, sub, match
# - Common patterns: \d, \w, \s, quantifiers *, +, ?, {n}
# - Character classes [abc]
# - Practical examples: validate email, find phone numbers
# ============================================


import re  # The regex module — always import this first!


# ============================================
# PART 1: Your First Regex
# ============================================

print("=" * 50)
print("PART 1: Your first regex")
print("=" * 50)

# re.search(pattern, string) — finds the FIRST match

text = "My phone number is 555-1234"

# Search for a pattern: three digits, a dash, four digits
match = re.search(r"\d{3}-\d{4}", text)

if match:
    print(f"Found: {match.group()}")      # "555-1234"
    print(f"Position: {match.start()}-{match.end()}")
else:
    print("No match found")

# --- WHAT JUST HAPPENED? ---
# r"\d{3}-\d{4}" is the pattern:
#   r"..."  = raw string (backslashes are literal, not escape sequences)
#   \d      = any digit (0-9)
#   {3}     = exactly 3 of the previous thing
#   -       = a literal dash
#   \d{4}   = exactly 4 digits
#
# So the pattern means: "3 digits, dash, 4 digits"
# re.search() found "555-1234" in the text!


# ============================================
# PART 2: Common Special Characters
# ============================================

print("\n" + "=" * 50)
print("PART 2: Common special characters")
print("=" * 50)

print(r"""
  CHARACTER CLASSES (match one character):
  \d    = any digit          [0-9]
  \D    = any NON-digit      [^0-9]
  \w    = any word character  [a-zA-Z0-9_]
  \W    = any NON-word char   [^a-zA-Z0-9_]
  \s    = any whitespace      [space, tab, newline]
  \S    = any NON-whitespace
  .     = any character EXCEPT newline

  QUANTIFIERS (how many):
  *     = 0 or more           "ab*c" matches "ac", "abc", "abbc"...
  +     = 1 or more           "ab+c" matches "abc", "abbc", but NOT "ac"
  ?     = 0 or 1 (optional)   "colou?r" matches "color" and "colour"
  {n}   = exactly n           "\d{3}" matches "123" but not "12"
  {n,m} = between n and m     "\d{2,4}" matches "12", "123", "1234"
  {n,}  = n or more           "\d{2,}" matches "12", "123", "1234567"

  ANCHORS (where in the string):
  ^     = start of string     "^Hello" matches "Hello world" not "Say Hello"
  $     = end of string       "world$" matches "Hello world" not "world cup"
""")


# ============================================
# PART 3: re.search() vs re.match() vs re.fullmatch()
# ============================================

print("=" * 50)
print("PART 3: search vs match vs fullmatch")
print("=" * 50)

text = "Call me at 555-1234 or 555-5678"

# re.search() — finds FIRST match ANYWHERE in string
result = re.search(r"\d{3}-\d{4}", text)
print(f"search: {result.group()}")        # "555-1234" (first one)

# re.match() — only matches at the BEGINNING of string
result = re.match(r"\d{3}-\d{4}", text)
print(f"match: {result}")                 # None (text starts with "Call")

result = re.match(r"Call", text)
print(f"match 'Call': {result.group()}")  # "Call" (it's at the start)

# re.fullmatch() — the ENTIRE string must match
result = re.fullmatch(r"\d{3}-\d{4}", "555-1234")
print(f"fullmatch '555-1234': {result.group()}")  # "555-1234"

result = re.fullmatch(r"\d{3}-\d{4}", "555-1234 extra")
print(f"fullmatch with extra: {result}")           # None


# ============================================
# PART 4: re.findall() — Find ALL Matches
# ============================================

print("\n" + "=" * 50)
print("PART 4: re.findall() — find all matches")
print("=" * 50)

# re.findall() returns a LIST of all matches.

text = "Call 555-1234, 555-5678, or 555-9999"

phone_numbers = re.findall(r"\d{3}-\d{4}", text)
print(f"All phone numbers: {phone_numbers}")
# ['555-1234', '555-5678', '555-9999']

# --- Example: Find all words ---
text = "Hello, World! Python is #1 awesome."
words = re.findall(r"\w+", text)
print(f"All words: {words}")
# ['Hello', 'World', 'Python', 'is', '1', 'awesome']

# --- Example: Find all numbers (including decimals) ---
text = "Prices: $10.99, $24.50, and $5.00"
prices = re.findall(r"\d+\.\d{2}", text)
print(f"Prices: {prices}")               # ['10.99', '24.50', '5.00']

# --- Example: Find all capitalized words ---
text = "Alice went to New York to visit Bob"
capitalized = re.findall(r"[A-Z][a-z]+", text)
print(f"Capitalized: {capitalized}")      # ['Alice', 'New', 'York', 'Bob']


# ============================================
# PART 5: re.sub() — Search and Replace
# ============================================

print("\n" + "=" * 50)
print("PART 5: re.sub() — search and replace")
print("=" * 50)

# re.sub(pattern, replacement, string) — replaces ALL matches.

# --- Example 1: Censor phone numbers ---
text = "Call me at 555-1234 or 555-5678"
censored = re.sub(r"\d{3}-\d{4}", "XXX-XXXX", text)
print(f"Censored: {censored}")
# "Call me at XXX-XXXX or XXX-XXXX"

# --- Example 2: Remove extra whitespace ---
messy = "Hello    World!    Python   is     great!"
clean = re.sub(r"\s+", " ", messy)
print(f"Cleaned: {clean}")               # "Hello World! Python is great!"

# --- Example 3: Remove HTML tags ---
html = "<h1>Title</h1><p>This is a <b>bold</b> paragraph.</p>"
plain = re.sub(r"<[^>]+>", "", html)
print(f"Plain text: {plain}")            # "TitleThis is a bold paragraph."

# --- Example 4: Replace with a function ---
def censor_word(match):
    word = match.group()
    return word[0] + "*" * (len(word) - 1)

text = "The secret password is banana"
censored = re.sub(r"\b\w{5,}\b", censor_word, text)
print(f"Censored: {censored}")           # "The s***** p******* is b*****"


# ============================================
# PART 6: Character Classes [...]
# ============================================

print("\n" + "=" * 50)
print("PART 6: Character classes [...]")
print("=" * 50)

# Square brackets define a SET of characters to match.

# [abc]    = match a, b, OR c
# [a-z]    = match any lowercase letter
# [A-Z]    = match any uppercase letter
# [0-9]    = match any digit (same as \d)
# [a-zA-Z] = match any letter
# [^abc]   = match anything EXCEPT a, b, c (^ inside [] means NOT)

text = "Hello World 123 !@#"

# Only letters:
letters = re.findall(r"[a-zA-Z]+", text)
print(f"Letters only: {letters}")        # ['Hello', 'World']

# Only digits:
digits = re.findall(r"[0-9]+", text)
print(f"Digits only: {digits}")          # ['123']

# Vowels:
vowels = re.findall(r"[aeiouAEIOU]", text)
print(f"Vowels: {vowels}")              # ['e', 'o', 'o']

# NOT letters or spaces:
special = re.findall(r"[^a-zA-Z\s]", text)
print(f"Special chars: {special}")       # ['1', '2', '3', '!', '@', '#']


# ============================================
# PART 7: Groups — Capturing Parts of a Match
# ============================================

print("\n" + "=" * 50)
print("PART 7: Groups — capturing parts")
print("=" * 50)

# Parentheses () create GROUPS within a pattern.
# You can extract individual parts of a match.

# --- Example: Extract area code and number ---
text = "Call (555) 123-4567"
match = re.search(r"\((\d{3})\)\s(\d{3})-(\d{4})", text)

if match:
    print(f"Full match: {match.group()}")     # "(555) 123-4567"
    print(f"Area code: {match.group(1)}")     # "555"
    print(f"First 3: {match.group(2)}")       # "123"
    print(f"Last 4: {match.group(3)}")        # "4567"

# --- Example: Named groups ---
text = "2025-12-25"
match = re.search(r"(?P<year>\d{4})-(?P<month>\d{2})-(?P<day>\d{2})", text)

if match:
    print(f"\nDate: {match.group()}")
    print(f"Year: {match.group('year')}")     # "2025"
    print(f"Month: {match.group('month')}")   # "12"
    print(f"Day: {match.group('day')}")       # "25"

# --- findall with groups returns tuples ---
text = "Alice: 92, Bob: 85, Charlie: 78"
pairs = re.findall(r"(\w+):\s(\d+)", text)
print(f"\nName-score pairs: {pairs}")
# [('Alice', '92'), ('Bob', '85'), ('Charlie', '78')]


# ============================================
# PART 8: Practical — Validate Email
# ============================================

print("\n" + "=" * 50)
print("PART 8: Validate email addresses")
print("=" * 50)

def is_valid_email(email):
    """Check if an email address has a valid format."""
    # Pattern: word chars/dots/hyphens @ word chars/dots/hyphens . 2-4 letters
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return bool(re.match(pattern, email))

# Test emails:
test_emails = [
    "alice@example.com",       # Valid
    "bob.smith@company.co.uk", # Valid
    "invalid@.com",            # Invalid
    "no-at-sign.com",          # Invalid
    "user@domain.c",           # Invalid (too short TLD)
    "test@test.com",           # Valid
    "@nousername.com",         # Invalid
]

for email in test_emails:
    status = "VALID" if is_valid_email(email) else "INVALID"
    print(f"  {email:35s} -> {status}")


# ============================================
# PART 9: Practical — Find Phone Numbers
# ============================================

print("\n" + "=" * 50)
print("PART 9: Find phone numbers in text")
print("=" * 50)

def find_phone_numbers(text):
    """Find various phone number formats in text."""
    # This pattern handles several formats:
    # 555-1234, (555) 123-4567, 555.123.4567, 555 123 4567
    pattern = r"""
        (?:\(?\d{3}\)?       # Optional area code: (555) or 555
        [-.\s]?)             # Optional separator: -, ., or space
        \d{3}                # First three digits
        [-.\s]               # Separator
        \d{4}                # Last four digits
    """
    return re.findall(pattern, text, re.VERBOSE)

text = """
Contact us:
- Main office: (555) 123-4567
- Support: 555-987-6543
- Fax: 555.111.2222
- Mobile: 555 333 4444
- Short: 555-1234
Email: info@company.com (not a phone number!)
"""

phones = find_phone_numbers(text)
print("Phone numbers found:")
for phone in phones:
    print(f"  {phone.strip()}")


# ============================================
# PART 10: Useful Regex Patterns (Cheat Sheet)
# ============================================

print("\n" + "=" * 50)
print("PART 10: Useful regex patterns")
print("=" * 50)

patterns = {
    "Digits only":       r"^\d+$",
    "Letters only":      r"^[a-zA-Z]+$",
    "Alphanumeric":      r"^[a-zA-Z0-9]+$",
    "Email (simple)":    r"^[\w.+-]+@[\w-]+\.[\w.]+$",
    "URL":               r"https?://[\w.-]+(?:/[\w.-]*)*",
    "Date (YYYY-MM-DD)": r"\d{4}-\d{2}-\d{2}",
    "Time (HH:MM)":      r"\d{2}:\d{2}",
    "IP Address":        r"\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}",
    "Hex color":         r"#[0-9a-fA-F]{6}",
    "Whitespace trim":   r"^\s+|\s+$",
}

for name, pattern in patterns.items():
    print(f"  {name:20s} -> {pattern}")


# ============================================
# PART 11: Flags (Options)
# ============================================

print("\n" + "=" * 50)
print("PART 11: Regex flags")
print("=" * 50)

# Flags modify how the regex engine works:

# re.IGNORECASE (re.I) — case-insensitive matching
text = "Hello HELLO hello"
matches = re.findall(r"hello", text, re.IGNORECASE)
print(f"Case insensitive: {matches}")    # ['Hello', 'HELLO', 'hello']

# re.MULTILINE (re.M) — ^ and $ match start/end of each LINE
text = "First line\nSecond line\nThird line"
starts = re.findall(r"^\w+", text, re.MULTILINE)
print(f"Line starts: {starts}")          # ['First', 'Second', 'Third']

# re.DOTALL (re.S) — dot (.) matches newlines too
text = "Hello\nWorld"
match = re.search(r"Hello.World", text, re.DOTALL)
print(f"Dotall: {match.group() if match else 'No match'}")  # "Hello\nWorld"

# re.VERBOSE (re.X) — allows comments in patterns
pattern = re.compile(r"""
    \d{3}       # Area code
    [-.]         # Separator
    \d{3}       # First three digits
    [-.]         # Separator
    \d{4}       # Last four digits
""", re.VERBOSE)

match = pattern.search("Call 555-123-4567")
if match:
    print(f"Verbose pattern: {match.group()}")


# ============================================
# PART 12: Compiling Patterns
# ============================================

print("\n" + "=" * 50)
print("PART 12: Compiling patterns")
print("=" * 50)

# If you use the same pattern many times, COMPILE it first.
# This is faster because the pattern is only processed once.

email_pattern = re.compile(r"^[\w.+-]+@[\w-]+\.[\w.]+$")

emails = ["alice@test.com", "invalid", "bob@mail.org", "@broken.com"]

for email in emails:
    if email_pattern.match(email):
        print(f"  {email} -> Valid")
    else:
        print(f"  {email} -> Invalid")


# ============================================
# --- KEY TAKEAWAYS ---
# ============================================
# 1. Regex lets you search for PATTERNS in text, not just exact strings
# 2. Always use RAW STRINGS: r"pattern" (so backslashes work right)
# 3. Key functions:
#    - re.search()    -> find first match
#    - re.findall()   -> find all matches
#    - re.sub()       -> search and replace
#    - re.match()     -> match at start only
# 4. \d = digit, \w = word char, \s = whitespace, . = any char
# 5. Quantifiers: * (0+), + (1+), ? (0 or 1), {n} (exactly n)
# 6. [abc] = character class, ^ = start, $ = end
# 7. () groups let you capture parts of a match
# 8. re.compile() for patterns you use repeatedly
# 9. Regex is powerful but can be hard to read — comment your patterns!
#
# The search bar analogy:
# - Regular search = "find the word 'hello'" (exact match)
# - Regex search   = "find anything that looks like a phone number" (pattern)
# ============================================


# ============================================
# --- TRY IT YOURSELF ---
# ============================================
# Exercise 1: Write a regex to find all dates in "MM/DD/YYYY" format
#             in a block of text.
#
# Exercise 2: Write a function that validates a password with regex:
#             - At least 8 characters
#             - At least one uppercase letter
#             - At least one digit
#             - At least one special character (!@#$%^&*)
#
# Exercise 3: Write a function that extracts all URLs from a text.
#
# Exercise 4: Write a function that replaces all email addresses
#             in a text with "[EMAIL REDACTED]".
# ============================================
