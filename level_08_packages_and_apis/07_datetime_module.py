# ============================================
# Level 8 - Lesson 7: The datetime Module
# ============================================
# Real-life analogy: Think of datetime like a CALENDAR and CLOCK
# combined into one tool. You can ask it "What time is it right
# now?", "What day was 100 days ago?", "How many days until my
# birthday?", or "Show me this date in a fancy format."
#
# Dates and times seem simple, but they get tricky fast -- time
# zones, leap years, daylight saving time, different formats
# around the world. Python's datetime module handles the heavy
# lifting so you don't have to.
#
# What you'll learn:
# - Getting the current date and time
# - Creating specific dates
# - Formatting dates with strftime()
# - Parsing date strings with strptime()
# - Timedelta: adding and subtracting time
# - Comparing dates
# ============================================


# --- THE CODE ---

from datetime import datetime, date, time, timedelta


# ---- Step 1: Getting the Current Date and Time ----
print("=" * 55)
print("1. Current Date and Time")
print("=" * 55)

# Get the current date AND time:
now = datetime.now()
print(f"Right now:    {now}")
print(f"Type:         {type(now)}")
print()

# Access individual parts:
print(f"Year:         {now.year}")
print(f"Month:        {now.month}")
print(f"Day:          {now.day}")
print(f"Hour:         {now.hour}")
print(f"Minute:       {now.minute}")
print(f"Second:       {now.second}")
print(f"Microsecond:  {now.microsecond}")
print()

# Get JUST the date (no time):
today = date.today()
print(f"Today's date: {today}")
print(f"Type:         {type(today)}")
print()

# Get the day of the week:
print(f"Day of week:  {now.weekday()}")       # 0=Monday, 6=Sunday
print(f"ISO weekday:  {now.isoweekday()}")    # 1=Monday, 7=Sunday
day_names = ["Monday", "Tuesday", "Wednesday", "Thursday",
             "Friday", "Saturday", "Sunday"]
print(f"Day name:     {day_names[now.weekday()]}")
print()


# ---- Step 2: Creating Specific Dates ----
print("=" * 55)
print("2. Creating Specific Dates")
print("=" * 55)

# Create a specific date (date only, no time):
birthday = date(1995, 6, 15)    # year, month, day
print(f"Birthday:      {birthday}")

# Create a specific datetime (date + time):
launch = datetime(2024, 1, 15, 9, 30, 0)   # year, month, day, hour, min, sec
print(f"Launch time:   {launch}")

# Create a time object (time only, no date):
alarm = time(7, 30, 0)    # hour, minute, second
print(f"Alarm set for: {alarm}")
print()

# Line-by-line:
# date(year, month, day)            -- Just a date
# datetime(year, month, day, h, m, s) -- Date and time
# time(hour, minute, second)        -- Just a time


# ---- Step 3: Formatting Dates with strftime() ----
# strftime = "STRING FORMAT TIME"
# It converts a datetime object INTO a formatted string.
# Think: datetime --> string

print("=" * 55)
print("3. Formatting with strftime()")
print("=" * 55)

now = datetime.now()

# Common format codes:
print("--- Format Codes ---")
print(f"%Y = Full year:        {now.strftime('%Y')}")       # 2026
print(f"%y = Short year:       {now.strftime('%y')}")       # 26
print(f"%m = Month (01-12):    {now.strftime('%m')}")       # 04
print(f"%B = Month name:       {now.strftime('%B')}")       # April
print(f"%b = Month short:      {now.strftime('%b')}")       # Apr
print(f"%d = Day (01-31):      {now.strftime('%d')}")       # 02
print(f"%A = Weekday name:     {now.strftime('%A')}")       # Thursday
print(f"%a = Weekday short:    {now.strftime('%a')}")       # Thu
print(f"%H = Hour 24h (00-23): {now.strftime('%H')}")       # 14
print(f"%I = Hour 12h (01-12): {now.strftime('%I')}")       # 02
print(f"%p = AM/PM:            {now.strftime('%p')}")       # PM
print(f"%M = Minute (00-59):   {now.strftime('%M')}")       # 30
print(f"%S = Second (00-59):   {now.strftime('%S')}")       # 45
print()

# Combine them into readable formats:
print("--- Common Formats ---")
print(f"US style:      {now.strftime('%m/%d/%Y')}")           # 04/02/2026
print(f"European:      {now.strftime('%d/%m/%Y')}")           # 02/04/2026
print(f"ISO format:    {now.strftime('%Y-%m-%d')}")           # 2026-04-02
print(f"Full:          {now.strftime('%B %d, %Y')}")          # April 02, 2026
print(f"With time:     {now.strftime('%Y-%m-%d %H:%M:%S')}")  # 2026-04-02 14:30:45
print(f"12-hour:       {now.strftime('%I:%M %p')}")           # 02:30 PM
print(f"Friendly:      {now.strftime('%A, %B %d, %Y at %I:%M %p')}")
print()

# Memory trick: strFtime = Format (datetime --> string)


# ---- Step 4: Parsing Date Strings with strptime() ----
# strptime = "STRING PARSE TIME"
# It converts a formatted string INTO a datetime object.
# Think: string --> datetime

print("=" * 55)
print("4. Parsing with strptime()")
print("=" * 55)

# You received a date as a string (maybe from user input or a file):
date_string = "2026-04-02"
parsed = datetime.strptime(date_string, "%Y-%m-%d")
print(f"String: '{date_string}'")
print(f"Parsed: {parsed}")
print(f"Type:   {type(parsed)}")
print()

# More examples:
examples = [
    ("03/15/2025", "%m/%d/%Y"),
    ("15-Mar-2025", "%d-%b-%Y"),
    ("March 15, 2025", "%B %d, %Y"),
    ("2025-03-15 14:30:00", "%Y-%m-%d %H:%M:%S"),
    ("03:30 PM", "%I:%M %p"),
]

print("--- Parsing Examples ---")
for date_str, fmt in examples:
    try:
        result = datetime.strptime(date_str, fmt)
        print(f"  '{date_str}' + '{fmt}' = {result}")
    except ValueError as e:
        print(f"  Error: {e}")
print()

# Memory trick: strPtime = Parse (string --> datetime)
#
# strftime = Format (F) = datetime --> string
# strptime = Parse  (P) = string --> datetime


# ---- Step 5: Handling Parse Errors ----
print("=" * 55)
print("5. Handling Parse Errors")
print("=" * 55)

# If the format doesn't match, you get a ValueError:
bad_strings = [
    ("2025/13/01", "%Y/%m/%d"),    # Month 13 doesn't exist!
    ("not-a-date", "%Y-%m-%d"),    # Totally wrong format
]

for date_str, fmt in bad_strings:
    try:
        result = datetime.strptime(date_str, fmt)
        print(f"  Parsed: {result}")
    except ValueError as e:
        print(f"  Error parsing '{date_str}': {e}")
print()


# ---- Step 6: Timedelta -- Adding and Subtracting Time ----
# Timedelta represents a DURATION -- a span of time.
# It's the difference between two dates.

print("=" * 55)
print("6. Timedelta -- Duration of Time")
print("=" * 55)

now = datetime.now()

# Create timedeltas:
one_day = timedelta(days=1)
one_week = timedelta(weeks=1)
two_hours = timedelta(hours=2)
complex_delta = timedelta(days=5, hours=3, minutes=30)

print(f"One day:       {one_day}")
print(f"One week:      {one_week}")
print(f"Two hours:     {two_hours}")
print(f"5d 3h 30m:     {complex_delta}")
print()

# Add time:
tomorrow = now + one_day
next_week = now + one_week
print(f"Now:           {now.strftime('%Y-%m-%d %H:%M')}")
print(f"Tomorrow:      {tomorrow.strftime('%Y-%m-%d %H:%M')}")
print(f"Next week:     {next_week.strftime('%Y-%m-%d %H:%M')}")
print()

# Subtract time:
yesterday = now - one_day
last_week = now - one_week
print(f"Yesterday:     {yesterday.strftime('%Y-%m-%d %H:%M')}")
print(f"Last week:     {last_week.strftime('%Y-%m-%d %H:%M')}")
print()

# More useful calculations:
thirty_days = now + timedelta(days=30)
ninety_days = now + timedelta(days=90)
print(f"In 30 days:    {thirty_days.strftime('%B %d, %Y')}")
print(f"In 90 days:    {ninety_days.strftime('%B %d, %Y')}")
print()


# ---- Step 7: Difference Between Two Dates ----
print("=" * 55)
print("7. Difference Between Dates")
print("=" * 55)

# Subtract two dates to get a timedelta:
new_year = datetime(2027, 1, 1)
now = datetime.now()
until_new_year = new_year - now

print(f"Today:             {now.strftime('%B %d, %Y')}")
print(f"New Year 2027:     {new_year.strftime('%B %d, %Y')}")
print(f"Days until:        {until_new_year.days}")
print(f"Total seconds:     {until_new_year.total_seconds():,.0f}")
print()

# Practical: how old is someone?
birthday = date(1995, 6, 15)
today = date.today()
age_delta = today - birthday
age_years = age_delta.days // 365   # Approximate (ignores leap years)

print(f"Birthday:    {birthday}")
print(f"Today:       {today}")
print(f"Days alive:  {age_delta.days:,}")
print(f"Approx age:  {age_years} years")
print()


# ---- Step 8: Comparing Dates ----
print("=" * 55)
print("8. Comparing Dates")
print("=" * 55)

# Dates can be compared with <, >, ==, <=, >=
date1 = datetime(2025, 6, 15)
date2 = datetime(2026, 1, 1)
date3 = datetime(2025, 6, 15)

print(f"date1: {date1.strftime('%Y-%m-%d')}")
print(f"date2: {date2.strftime('%Y-%m-%d')}")
print(f"date3: {date3.strftime('%Y-%m-%d')}")
print()

print(f"date1 < date2:  {date1 < date2}")    # True (earlier)
print(f"date1 > date2:  {date1 > date2}")    # False
print(f"date1 == date3: {date1 == date3}")    # True (same date)
print(f"date1 != date2: {date1 != date2}")    # True (different)
print()

# Practical: is an event in the past or future?
event = datetime(2026, 12, 25)
now = datetime.now()

if event > now:
    days_left = (event - now).days
    print(f"Christmas 2026 is in {days_left} days (future)")
elif event < now:
    days_ago = (now - event).days
    print(f"Christmas 2026 was {days_ago} days ago (past)")
else:
    print("It's Christmas 2026 right now!")
print()

# Sort a list of dates:
events = [
    datetime(2026, 12, 25),
    datetime(2026, 7, 4),
    datetime(2026, 1, 1),
    datetime(2026, 10, 31),
]

events_sorted = sorted(events)
print("Events in chronological order:")
for event in events_sorted:
    print(f"  {event.strftime('%B %d, %Y')}")
print()


# ---- Step 9: Practical Examples ----
print("=" * 55)
print("9. Practical Examples")
print("=" * 55)

# Example 1: Generate a list of the next 7 days
print("--- Next 7 days ---")
today = date.today()
for i in range(7):
    day = today + timedelta(days=i)
    print(f"  {day.strftime('%A, %B %d')}")
print()

# Example 2: Log timestamp
print("--- Timestamp for logging ---")
timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
log_filename = f"app_{timestamp}.log"
print(f"  Log file: {log_filename}")
print()

# Example 3: Calculate business days (simple version)
print("--- Business days in next 2 weeks ---")
business_days = 0
for i in range(14):
    day = today + timedelta(days=i)
    if day.weekday() < 5:    # Monday=0 through Friday=4
        business_days += 1
        name = day_names[day.weekday()]
        print(f"  {day} ({name})")
print(f"Total business days: {business_days}")
print()

# Example 4: Age calculator
print("--- Age Calculator ---")
def calculate_age(birth_date):
    """Calculate exact age in years, months, and days."""
    today = date.today()
    years = today.year - birth_date.year
    # Adjust if birthday hasn't happened yet this year
    if (today.month, today.day) < (birth_date.month, birth_date.day):
        years -= 1
    return years

sample_birthday = date(1995, 6, 15)
age = calculate_age(sample_birthday)
print(f"  Born: {sample_birthday}")
print(f"  Age:  {age} years old")
print()


# --- WHAT JUST HAPPENED? ---
# 1. `datetime.now()` gets the current date and time.
# 2. `date.today()` gets just today's date (no time).
# 3. `strftime()` FORMATS a datetime into a string (F = Format).
# 4. `strptime()` PARSES a string into a datetime (P = Parse).
# 5. `timedelta` represents a duration (days, hours, minutes).
# 6. You can add/subtract timedeltas to/from dates.
# 7. Subtracting two dates gives you a timedelta.
# 8. Dates can be compared with <, >, ==, etc.
#
# Calendar analogy recap:
#   datetime.now() = "Look at the clock right now"
#   strftime()     = "Write the date in a specific format"
#   strptime()     = "Read a date written in a specific format"
#   timedelta      = "Move forward or backward on the calendar"
#   Comparing      = "Which date comes first?"


# --- KEY TAKEAWAYS ---
# 1. datetime = date + time combined; date = just date; time = just time
# 2. strftime() formats: datetime --> string (%Y, %m, %d, %H, %M, %S)
# 3. strptime() parses: string --> datetime (provide the format pattern)
# 4. timedelta for adding/subtracting: days, hours, minutes, seconds, weeks
# 5. Subtract dates to get duration: date2 - date1 = timedelta
# 6. Compare dates with standard operators: <, >, ==, !=
# 7. .weekday() returns 0=Mon to 6=Sun; .isoweekday() returns 1=Mon to 7=Sun


# --- TRY IT YOURSELF ---
# 1. Print today's date in 3 different formats.
# 2. Calculate how many days until your next birthday.
# 3. Parse the string "15/03/2025 14:30" into a datetime object.
# 4. Generate a list of all Fridays in the current month.
# 5. Build a simple countdown timer that shows days, hours, and
#    minutes until a date you choose.
