# ============================================
# Level 9 - Challenge 4: FastAPI Hello World with Type Validation
# ============================================
# Build a FastAPI app with type-validated parameters.
#
# Skills tested:
# - Creating a FastAPI app
# - Path parameters with type hints
# - Query parameters with defaults
# - Automatic validation
# ============================================

# INSTRUCTIONS:
# Build a FastAPI app with these endpoints:
#
# 1. GET /
#    -> Return {"message": "Welcome to FastAPI!"}
#
# 2. GET /items/{item_id}
#    -> item_id must be an integer
#    -> Return {"item_id": item_id, "name": f"Item #{item_id}"}
#
# 3. GET /users/{user_id}/posts/{post_id}
#    -> Both must be integers
#    -> Return {"user_id": user_id, "post_id": post_id}
#
# 4. GET /search?q=<query>&limit=<limit>&page=<page>
#    -> q is required (str)
#    -> limit is optional, default 10 (int)
#    -> page is optional, default 1 (int)
#    -> Return {"query": q, "limit": limit, "page": page,
#               "results": [f"Result {i}" for i in range(1, limit+1)]}
#
# 5. GET /calculate/{operation}?a=<a>&b=<b>
#    -> operation is a path param (str): "add", "subtract", "multiply"
#    -> a and b are required query params (float)
#    -> Return {"operation": operation, "a": a, "b": b, "result": <result>}
#    -> For unknown operations, return {"error": "Unknown operation"}
#
# To test:
#   1. Run: uvicorn challenge_04:app --reload
#   2. Open http://127.0.0.1:8000/docs
#   3. Test every endpoint from the interactive docs!

# Install first: pip install fastapi uvicorn

from fastapi import FastAPI

app = FastAPI(title="FastAPI Challenge")


# ---- Endpoint 1: Home ----
# YOUR CODE HERE


# ---- Endpoint 2: Get Item by ID ----
# YOUR CODE HERE


# ---- Endpoint 3: User Post ----
# YOUR CODE HERE


# ---- Endpoint 4: Search with Query Params ----
# YOUR CODE HERE


# ---- Endpoint 5: Calculator ----
# YOUR CODE HERE


# ---- Run with Python ----
if __name__ == "__main__":
    import uvicorn
    print("FastAPI Challenge running!")
    print("Docs: http://127.0.0.1:8000/docs")
    uvicorn.run("challenge_04:app", host="127.0.0.1", port=8000, reload=True)
