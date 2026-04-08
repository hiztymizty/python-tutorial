# Level 9: Web Frameworks & Automation

## From Building Tools for Yourself to Building Tools for the World

You have conquered eight levels of Python. You can write functions, build classes, handle files, use packages, and talk to APIs. That is impressive.

Now it is time to flip the script.

---

## Real-Life Analogy

So far, you have been building tools for yourself -- like a chef cooking meals in their own kitchen. Now you are **opening a restaurant**. People (clients) walk in, look at the menu, and send an order (request). Your kitchen (server) prepares the food and sends it back (response). You need a system to handle orders, track ingredients (database), and make sure everything runs smoothly.

A **web framework** is your restaurant's operating system. It handles the boring stuff -- taking orders, routing them to the right chef, formatting the plates -- so you can focus on the food (your app's logic).

---

## What This Level Covers

- How the web works (HTTP, requests, responses)
- Flask -- a lightweight web framework (the food truck)
- Building CRUD APIs with Flask
- FastAPI -- a modern, fast framework (the smart kitchen)
- Pydantic -- data validation (the form checker)
- Databases with SQLite (the super-powered spreadsheet)
- SQLAlchemy ORM (the translator between Python and databases)
- Web scraping with BeautifulSoup (the newspaper clipper)
- API testing (quality control for your restaurant)

---

## Learning Goals

By the end of Level 9, you will be able to:

1. Explain how HTTP requests and responses work
2. Build a simple web application with Flask
3. Create a full CRUD API (Create, Read, Update, Delete)
4. Build a modern API with FastAPI and automatic documentation
5. Validate data with Pydantic models
6. Store data persistently with SQLite and raw SQL
7. Use SQLAlchemy ORM to work with databases through Python objects
8. Scrape data from websites with BeautifulSoup
9. Write tests for your APIs

---

## Lessons

| #  | File | Topic |
|----|------|-------|
| 1  | `01_how_the_web_works.py` | HTTP, requests, responses, status codes |
| 2  | `02_flask_basics.py` | Flask hello world, routes, JSON |
| 3  | `03_flask_crud.py` | Building a CRUD API with Flask |
| 4  | `04_fastapi_basics.py` | FastAPI hello world, auto docs, type validation |
| 5  | `05_fastapi_pydantic.py` | Pydantic models and data validation |
| 6  | `06_database_basics.py` | SQLite and raw SQL with Python |
| 7  | `07_sqlalchemy_orm.py` | SQLAlchemy ORM for database operations |
| 8  | `08_web_scraping.py` | BeautifulSoup and extracting web data |
| 9  | `09_api_testing.py` | Testing your APIs with requests and pytest |

## Challenges

After each lesson, complete the matching challenge in the `challenges/` folder to practice what you learned.

| # | File | Task |
|---|------|------|
| 1 | `challenge_01.py` | Make HTTP requests and examine responses |
| 2 | `challenge_02.py` | Build a Flask hello world with 3 routes |
| 3 | `challenge_03.py` | Build a Flask CRUD API for a to-do list |
| 4 | `challenge_04.py` | Build a FastAPI hello world with type-validated params |
| 5 | `challenge_05.py` | Create Pydantic models for a product catalog |
| 6 | `challenge_06.py` | Create a SQLite database and perform CRUD with raw SQL |
| 7 | `challenge_07.py` | Rewrite the SQLite CRUD using SQLAlchemy |
| 8 | `challenge_08.py` | Scrape quotes from a practice website |
| 9 | `challenge_09.py` | Write test scripts for a simple API |

## Capstone Project

Once you finish all nine lessons, head to the `capstone/` folder to build your **Bookmark Manager API** -- a full-featured FastAPI application with persistent SQLite storage, Pydantic validation, and CRUD operations!

---

## Prerequisites

Before starting, install the packages you will need:

```bash
pip install flask fastapi uvicorn sqlalchemy beautifulsoup4 requests pytest httpx
```

---

## How to Use This Level

1. Open each lesson file in order (01 through 09)
2. **Read the code at the top first** -- try to guess what it does
3. Run the file to see the output
4. Read the explanations below the code
5. Complete the matching challenge
6. Move to the next lesson
7. Finish with the capstone project

Happy coding!
