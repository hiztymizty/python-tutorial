# ============================================
# Level 9 - Lesson 9: API Testing
# ============================================
# Real-life analogy: Imagine you built a vending machine.
# Before putting it in a mall, you'd test it:
#   - Put in a dollar -> Does a soda come out? (success)
#   - Put in a button -> Nothing happens (bad input)
#   - Ask for item #99 -> "Item not found" (not found)
#   - Put in 50 cents -> "Not enough money" (validation error)
#
# API testing is the same thing. You send requests to your
# API and check: "Did I get the right response?"
#
# What you'll learn:
# - Why testing your APIs matters
# - Using requests to test your own API
# - Writing simple test scripts
# - Introduction to pytest for API testing
# - Testing different scenarios: success, not found, bad input
# ============================================

# NOTE: This file has TWO parts:
#
# PART A: A small Flask API to test against (the "vending machine")
# PART B: Test functions using pytest (the "testers")
#
# To run the API:
#   python 09_api_testing.py serve
#
# To run the tests (in a separate terminal, while the API is running):
#   python 09_api_testing.py test
#
# Or use pytest (recommended):
#   pip install pytest requests
#   pytest 09_api_testing.py -v

import sys
import requests


# --- THE CODE ---

# =============================================
# PART A: The API (Our "Vending Machine")
# =============================================
# This is a simple Flask API that we'll write tests for.
# In real projects, your API and tests would be in separate files.

def create_app():
    """Create and configure the Flask app."""
    from flask import Flask, jsonify, request

    app = Flask(__name__)

    # In-memory "database"
    todos = [
        {"id": 1, "task": "Learn Python", "done": False},
        {"id": 2, "task": "Build an API", "done": False},
        {"id": 3, "task": "Write tests", "done": True},
    ]
    next_id = 4

    @app.route("/todos", methods=["GET"])
    def get_todos():
        return jsonify(todos)

    @app.route("/todos/<int:todo_id>", methods=["GET"])
    def get_todo(todo_id):
        for todo in todos:
            if todo["id"] == todo_id:
                return jsonify(todo)
        return jsonify({"error": "Todo not found"}), 404

    @app.route("/todos", methods=["POST"])
    def create_todo():
        nonlocal next_id
        data = request.get_json()
        if not data or "task" not in data:
            return jsonify({"error": "Missing 'task' field"}), 400

        new_todo = {
            "id": next_id,
            "task": data["task"],
            "done": data.get("done", False),
        }
        todos.append(new_todo)
        next_id += 1
        return jsonify(new_todo), 201

    @app.route("/todos/<int:todo_id>", methods=["PUT"])
    def update_todo(todo_id):
        data = request.get_json()
        if not data:
            return jsonify({"error": "No data provided"}), 400
        for todo in todos:
            if todo["id"] == todo_id:
                todo["task"] = data.get("task", todo["task"])
                todo["done"] = data.get("done", todo["done"])
                return jsonify(todo)
        return jsonify({"error": "Todo not found"}), 404

    @app.route("/todos/<int:todo_id>", methods=["DELETE"])
    def delete_todo(todo_id):
        for i, todo in enumerate(todos):
            if todo["id"] == todo_id:
                deleted = todos.pop(i)
                return jsonify({"message": f"Deleted: {deleted['task']}"})
        return jsonify({"error": "Todo not found"}), 404

    return app


# =============================================
# PART B: The Tests
# =============================================

# ---- Approach 1: Simple Test Script with requests ----
# The most basic way to test -- just call your API and check results.
# This is great for quick manual testing.

BASE_URL = "http://127.0.0.1:5000"


def simple_test_get_all():
    """Test: GET /todos should return a list."""
    print("TEST: GET /todos (all todos)")
    response = requests.get(f"{BASE_URL}/todos")

    assert response.status_code == 200, f"Expected 200, got {response.status_code}"
    data = response.json()
    assert isinstance(data, list), "Expected a list"
    assert len(data) >= 1, "Expected at least one todo"

    print(f"  PASS - Got {len(data)} todos, status {response.status_code}")
    return True


def simple_test_get_one():
    """Test: GET /todos/1 should return a single todo."""
    print("TEST: GET /todos/1 (single todo)")
    response = requests.get(f"{BASE_URL}/todos/1")

    assert response.status_code == 200
    data = response.json()
    assert data["id"] == 1
    assert "task" in data
    assert "done" in data

    print(f"  PASS - Got todo: '{data['task']}'")
    return True


def simple_test_not_found():
    """Test: GET /todos/999 should return 404."""
    print("TEST: GET /todos/999 (not found)")
    response = requests.get(f"{BASE_URL}/todos/999")

    assert response.status_code == 404, f"Expected 404, got {response.status_code}"
    data = response.json()
    assert "error" in data

    print(f"  PASS - Got 404 with error: '{data['error']}'")
    return True


def simple_test_create():
    """Test: POST /todos should create a new todo."""
    print("TEST: POST /todos (create)")
    response = requests.post(
        f"{BASE_URL}/todos",
        json={"task": "Test-created todo", "done": False},
    )

    assert response.status_code == 201, f"Expected 201, got {response.status_code}"
    data = response.json()
    assert data["task"] == "Test-created todo"
    assert data["done"] is False
    assert "id" in data

    print(f"  PASS - Created todo with id {data['id']}")
    return data["id"]  # Return the ID for cleanup


def simple_test_create_bad_input():
    """Test: POST /todos with missing 'task' should return 400."""
    print("TEST: POST /todos (bad input -- no task)")
    response = requests.post(
        f"{BASE_URL}/todos",
        json={"done": True},  # Missing the required 'task' field!
    )

    assert response.status_code == 400, f"Expected 400, got {response.status_code}"
    data = response.json()
    assert "error" in data

    print(f"  PASS - Got 400 with error: '{data['error']}'")
    return True


def simple_test_update():
    """Test: PUT /todos/1 should update the todo."""
    print("TEST: PUT /todos/1 (update)")
    response = requests.put(
        f"{BASE_URL}/todos/1",
        json={"task": "Learn Python (updated)", "done": True},
    )

    assert response.status_code == 200
    data = response.json()
    assert data["task"] == "Learn Python (updated)"
    assert data["done"] is True

    print(f"  PASS - Updated todo: '{data['task']}', done={data['done']}")
    return True


def simple_test_delete():
    """Test: DELETE /todos/3 should remove the todo."""
    print("TEST: DELETE /todos/3 (delete)")
    response = requests.delete(f"{BASE_URL}/todos/3")

    assert response.status_code == 200
    data = response.json()
    assert "message" in data

    print(f"  PASS - {data['message']}")

    # Verify it's gone
    verify = requests.get(f"{BASE_URL}/todos/3")
    assert verify.status_code == 404, "Deleted todo should return 404"
    print(f"  PASS - Verified: todo 3 is gone (404)")
    return True


def run_simple_tests():
    """Run all simple tests."""
    print("=" * 50)
    print("RUNNING SIMPLE API TESTS")
    print(f"Testing against: {BASE_URL}")
    print("=" * 50)
    print()

    # First, check if the API is running
    try:
        requests.get(f"{BASE_URL}/todos", timeout=2)
    except requests.ConnectionError:
        print("ERROR: Cannot connect to the API!")
        print("Make sure the API is running first:")
        print("  python 09_api_testing.py serve")
        return

    tests = [
        simple_test_get_all,
        simple_test_get_one,
        simple_test_not_found,
        simple_test_create,
        simple_test_create_bad_input,
        simple_test_update,
        simple_test_delete,
    ]

    passed = 0
    failed = 0

    for test in tests:
        try:
            test()
            passed += 1
        except AssertionError as e:
            print(f"  FAIL - {e}")
            failed += 1
        except Exception as e:
            print(f"  ERROR - {e}")
            failed += 1
        print()

    print("=" * 50)
    print(f"RESULTS: {passed} passed, {failed} failed, {passed + failed} total")
    print("=" * 50)


# ---- Approach 2: pytest (The Professional Way) ----
#
# pytest is Python's most popular testing framework.
# It makes writing and running tests much easier.
#
# Install: pip install pytest
# Run:     pytest 09_api_testing.py -v
#
# pytest automatically finds functions that start with "test_"
# and runs them. If an assertion fails, pytest shows a clear error.

# pytest fixtures let you set up shared test data:

import pytest


@pytest.fixture
def api_url():
    """Base URL for the API."""
    return "http://127.0.0.1:5000"


@pytest.fixture
def sample_todo():
    """A sample todo for testing."""
    return {"task": "pytest-created todo", "done": False}


# ---- pytest test functions ----
# Each function tests one specific scenario.
# The name should describe what's being tested.

class TestGetTodos:
    """Tests for GET /todos endpoints."""

    def test_get_all_todos_returns_list(self, api_url):
        """GET /todos should return a list of todos."""
        response = requests.get(f"{api_url}/todos")
        assert response.status_code == 200
        data = response.json()
        assert isinstance(data, list)

    def test_get_all_todos_has_items(self, api_url):
        """GET /todos should return at least one todo."""
        response = requests.get(f"{api_url}/todos")
        data = response.json()
        assert len(data) >= 1

    def test_todo_has_required_fields(self, api_url):
        """Each todo should have id, task, and done fields."""
        response = requests.get(f"{api_url}/todos")
        data = response.json()
        for todo in data:
            assert "id" in todo, "Missing 'id' field"
            assert "task" in todo, "Missing 'task' field"
            assert "done" in todo, "Missing 'done' field"

    def test_get_single_todo(self, api_url):
        """GET /todos/1 should return the todo with id=1."""
        response = requests.get(f"{api_url}/todos/1")
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == 1

    def test_get_nonexistent_todo(self, api_url):
        """GET /todos/999 should return 404."""
        response = requests.get(f"{api_url}/todos/999")
        assert response.status_code == 404
        data = response.json()
        assert "error" in data


class TestCreateTodo:
    """Tests for POST /todos endpoint."""

    def test_create_todo_success(self, api_url, sample_todo):
        """POST /todos with valid data should return 201."""
        response = requests.post(f"{api_url}/todos", json=sample_todo)
        assert response.status_code == 201
        data = response.json()
        assert data["task"] == sample_todo["task"]
        assert "id" in data

    def test_create_todo_missing_task(self, api_url):
        """POST /todos without 'task' should return 400."""
        response = requests.post(f"{api_url}/todos", json={"done": True})
        assert response.status_code == 400

    def test_create_todo_empty_body(self, api_url):
        """POST /todos with empty body should return 400."""
        response = requests.post(
            f"{api_url}/todos",
            data="",
            headers={"Content-Type": "application/json"},
        )
        # Flask returns 400 or 415 for bad JSON
        assert response.status_code in [400, 415]


class TestUpdateTodo:
    """Tests for PUT /todos/<id> endpoint."""

    def test_update_todo_success(self, api_url):
        """PUT /todos/1 with valid data should update the todo."""
        response = requests.put(
            f"{api_url}/todos/1",
            json={"task": "Updated task", "done": True},
        )
        assert response.status_code == 200
        data = response.json()
        assert data["done"] is True

    def test_update_nonexistent_todo(self, api_url):
        """PUT /todos/999 should return 404."""
        response = requests.put(
            f"{api_url}/todos/999",
            json={"task": "Doesn't exist"},
        )
        assert response.status_code == 404


class TestDeleteTodo:
    """Tests for DELETE /todos/<id> endpoint."""

    def test_delete_nonexistent_todo(self, api_url):
        """DELETE /todos/999 should return 404."""
        response = requests.delete(f"{api_url}/todos/999")
        assert response.status_code == 404


# ---- Run the appropriate mode ----
if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "serve":
        # Run the Flask API
        print("Starting the Todo API...")
        print("Open http://127.0.0.1:5000/todos in your browser")
        print("Then run tests in another terminal:")
        print("  python 09_api_testing.py test")
        print("  OR: pytest 09_api_testing.py -v")
        print("\nPress Ctrl+C to stop.\n")
        app = create_app()
        app.run(debug=True)

    elif len(sys.argv) > 1 and sys.argv[1] == "test":
        # Run the simple test script
        run_simple_tests()

    else:
        print("Usage:")
        print("  python 09_api_testing.py serve    Start the API server")
        print("  python 09_api_testing.py test     Run simple tests")
        print("  pytest 09_api_testing.py -v       Run pytest tests")
        print()
        print("Step 1: Start the server in one terminal:")
        print("  python 09_api_testing.py serve")
        print()
        print("Step 2: Run tests in another terminal:")
        print("  python 09_api_testing.py test")


# --- WHAT JUST HAPPENED? ---
#
# We learned two approaches to API testing:
#
# APPROACH 1: Simple Test Scripts
#   - Use requests.get(), .post(), .put(), .delete() to call your API
#   - Check response.status_code for the expected HTTP status
#   - Check response.json() for the expected data
#   - Use assert statements to verify expectations
#   - Good for: quick manual testing, learning
#
# APPROACH 2: pytest
#   - Functions named test_* are discovered automatically
#   - Fixtures provide shared test setup (@pytest.fixture)
#   - Classes group related tests (TestGetTodos, TestCreateTodo)
#   - Run with: pytest filename.py -v
#   - Good for: professional projects, CI/CD pipelines
#
# WHAT WE TESTED:
#
#   Scenario              HTTP Method   Expected Status
#   -------------------   -----------   ---------------
#   List all todos        GET           200
#   Get one todo          GET           200
#   Todo not found        GET           404
#   Create a todo         POST          201
#   Missing required data POST          400
#   Update a todo         PUT           200
#   Update nonexistent    PUT           404
#   Delete a todo         DELETE        200
#   Delete nonexistent    DELETE        404
#
# The key pattern for EVERY test:
#   1. ARRANGE -- Set up the data you need
#   2. ACT -- Make the API call
#   3. ASSERT -- Check the response

# --- KEY TAKEAWAYS ---
# 1. API testing ensures your endpoints work correctly before users find bugs.
# 2. Use requests library to call your API: .get(), .post(), .put(), .delete().
# 3. Always check both status_code AND response body.
# 4. Test the "happy path" (success) AND "sad paths" (errors).
# 5. pytest is the professional standard -- test functions start with test_.
# 6. Fixtures (@pytest.fixture) provide reusable test setup.
# 7. The AAA pattern: Arrange, Act, Assert.
# 8. Run pytest with -v for verbose output showing each test result.

# --- TRY IT YOURSELF ---
# 1. Add a test that creates a todo, then verifies it appears in GET /todos.
# 2. Add a test for creating a todo with an empty string as the task.
# 3. Add a test that creates, updates, and then deletes the same todo.
# 4. Try running: pytest 09_api_testing.py -v --tb=short
#    (--tb=short shows shorter error messages)
# 5. Add a test for partial updates (PUT with only "done" field).
