# ============================================
# Level 9 - Challenge 9: API Test Suite
# ============================================
# Write test scripts for a simple API.
#
# Skills tested:
# - Using requests to call API endpoints
# - Asserting status codes and response data
# - Testing success and error scenarios
# - Writing pytest-style tests
# ============================================

# INSTRUCTIONS:
# This challenge has two parts:
#
# PART A: A simple Flask API is provided (already complete).
# PART B: You write the test functions.
#
# To run:
#   1. Start the server:  python challenge_09.py serve
#   2. Run your tests:    python challenge_09.py test
#   Or use pytest:        pytest challenge_09.py -v
#
# The API manages a list of "notes" with these endpoints:
#   GET    /notes           -> List all notes
#   GET    /notes/<id>      -> Get a single note
#   POST   /notes           -> Create a note (body: {"title": "...", "content": "..."})
#   PUT    /notes/<id>      -> Update a note
#   DELETE /notes/<id>      -> Delete a note
#
# Each note: {"id": 1, "title": "My Note", "content": "Some text"}

import sys
import requests

BASE_URL = "http://127.0.0.1:5050"


# =============================================
# PART A: The Notes API (already complete)
# =============================================

def create_app():
    from flask import Flask, jsonify, request

    app = Flask(__name__)

    notes = [
        {"id": 1, "title": "Welcome", "content": "This is your first note."},
        {"id": 2, "title": "Shopping", "content": "Buy milk, eggs, bread."},
        {"id": 3, "title": "Ideas", "content": "Learn FastAPI next."},
    ]
    next_id = 4

    @app.route("/notes", methods=["GET"])
    def get_notes():
        return jsonify(notes)

    @app.route("/notes/<int:note_id>", methods=["GET"])
    def get_note(note_id):
        for note in notes:
            if note["id"] == note_id:
                return jsonify(note)
        return jsonify({"error": "Note not found"}), 404

    @app.route("/notes", methods=["POST"])
    def create_note():
        nonlocal next_id
        data = request.get_json()
        if not data or "title" not in data:
            return jsonify({"error": "Missing 'title' field"}), 400
        note = {
            "id": next_id,
            "title": data["title"],
            "content": data.get("content", ""),
        }
        notes.append(note)
        next_id += 1
        return jsonify(note), 201

    @app.route("/notes/<int:note_id>", methods=["PUT"])
    def update_note(note_id):
        data = request.get_json()
        if not data:
            return jsonify({"error": "No data provided"}), 400
        for note in notes:
            if note["id"] == note_id:
                note["title"] = data.get("title", note["title"])
                note["content"] = data.get("content", note["content"])
                return jsonify(note)
        return jsonify({"error": "Note not found"}), 404

    @app.route("/notes/<int:note_id>", methods=["DELETE"])
    def delete_note(note_id):
        for i, note in enumerate(notes):
            if note["id"] == note_id:
                deleted = notes.pop(i)
                return jsonify({"message": f"Deleted: {deleted['title']}"})
        return jsonify({"error": "Note not found"}), 404

    return app


# =============================================
# PART B: Your Tests (complete these!)
# =============================================

def test_1_get_all_notes():
    """
    Test: GET /notes should return a list with status 200.
    Assert:
    - Status code is 200
    - Response is a list
    - List has at least 1 item
    """
    # YOUR CODE HERE
    # response = requests.get(f"{BASE_URL}/notes")
    # assert response.status_code == ...
    # data = response.json()
    # assert isinstance(data, ...)
    # assert len(data) >= ...
    pass


def test_2_get_single_note():
    """
    Test: GET /notes/1 should return a note with id=1.
    Assert:
    - Status code is 200
    - Response has "id", "title", "content" fields
    - id is 1
    """
    # YOUR CODE HERE
    pass


def test_3_get_nonexistent_note():
    """
    Test: GET /notes/999 should return 404.
    Assert:
    - Status code is 404
    - Response has an "error" field
    """
    # YOUR CODE HERE
    pass


def test_4_create_note_success():
    """
    Test: POST /notes with valid data should return 201.
    Send: {"title": "Test Note", "content": "Test content"}
    Assert:
    - Status code is 201
    - Response has an "id" field
    - title matches what we sent
    - content matches what we sent
    """
    # YOUR CODE HERE
    pass


def test_5_create_note_missing_title():
    """
    Test: POST /notes without "title" should return 400.
    Send: {"content": "No title here"}
    Assert:
    - Status code is 400
    - Response has an "error" field
    """
    # YOUR CODE HERE
    pass


def test_6_create_note_empty_body():
    """
    Test: POST /notes with empty body should return 400.
    Assert:
    - Status code is 400 or 415
    """
    # YOUR CODE HERE
    pass


def test_7_update_note_success():
    """
    Test: PUT /notes/1 should update the note and return 200.
    Send: {"title": "Updated Title"}
    Assert:
    - Status code is 200
    - title is "Updated Title"
    - content is unchanged (still the original value)
    """
    # YOUR CODE HERE
    pass


def test_8_update_nonexistent_note():
    """
    Test: PUT /notes/999 should return 404.
    Assert:
    - Status code is 404
    """
    # YOUR CODE HERE
    pass


def test_9_delete_note():
    """
    Test: DELETE /notes/3 should return 200 with a message.
    Then: GET /notes/3 should return 404 (it's gone!).
    Assert:
    - DELETE status code is 200
    - DELETE response has "message" field
    - GET /notes/3 returns 404
    """
    # YOUR CODE HERE
    pass


def test_10_full_lifecycle():
    """
    BONUS: Test the full create-read-update-delete lifecycle.
    1. POST a new note -> verify 201
    2. GET that note by id -> verify it exists
    3. PUT to update the note -> verify changes
    4. DELETE the note -> verify 200
    5. GET the note again -> verify 404
    """
    # YOUR CODE HERE
    pass


# ---- Test Runner ----
def run_tests():
    """Run all tests."""
    print("=" * 50)
    print("CHALLENGE 9: API Test Suite")
    print(f"Testing: {BASE_URL}")
    print("=" * 50)

    try:
        requests.get(f"{BASE_URL}/notes", timeout=2)
    except requests.ConnectionError:
        print("\nERROR: Cannot connect to the API!")
        print("Start the server first:")
        print("  python challenge_09.py serve")
        return

    tests = [
        ("Test 1: GET all notes", test_1_get_all_notes),
        ("Test 2: GET single note", test_2_get_single_note),
        ("Test 3: GET nonexistent", test_3_get_nonexistent_note),
        ("Test 4: POST create note", test_4_create_note_success),
        ("Test 5: POST missing title", test_5_create_note_missing_title),
        ("Test 6: POST empty body", test_6_create_note_empty_body),
        ("Test 7: PUT update note", test_7_update_note_success),
        ("Test 8: PUT nonexistent", test_8_update_nonexistent_note),
        ("Test 9: DELETE note", test_9_delete_note),
        ("Test 10: Full lifecycle", test_10_full_lifecycle),
    ]

    passed = 0
    for name, func in tests:
        try:
            result = func()
            if result is None:
                print(f"  [ ] {name} -- Not implemented yet")
            else:
                print(f"  [x] {name} -- PASSED")
                passed += 1
        except AssertionError as e:
            print(f"  [ ] {name} -- FAILED: {e}")
        except Exception as e:
            print(f"  [ ] {name} -- ERROR: {e}")

    print(f"\nScore: {passed}/{len(tests)}")


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "serve":
        print("Starting Notes API on port 5050...")
        print("Then run tests: python challenge_09.py test")
        app = create_app()
        app.run(port=5050, debug=True)
    elif len(sys.argv) > 1 and sys.argv[1] == "test":
        run_tests()
    else:
        print("Usage:")
        print("  python challenge_09.py serve   Start the API")
        print("  python challenge_09.py test    Run the tests")
        print("  pytest challenge_09.py -v      Run with pytest")
