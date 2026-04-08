# ============================================
# Level 9 - Challenge 5: Pydantic Product Catalog
# ============================================
# Create Pydantic models for a product catalog.
#
# Skills tested:
# - Creating Pydantic BaseModel classes
# - Field validation with constraints
# - Optional fields and defaults
# - Nested models
# - Response models
# ============================================

# INSTRUCTIONS:
# Create Pydantic models and FastAPI endpoints for a product catalog.
#
# MODELS TO CREATE:
#
# 1. Category (BaseModel):
#    - name: str (required, min 1 char, max 50 chars)
#    - description: str (optional, default None)
#
# 2. ProductCreate (BaseModel):
#    - name: str (required, min 1 char, max 200 chars)
#    - price: float (required, must be > 0)
#    - description: str (optional, default None, max 1000 chars)
#    - category: str (required)
#    - in_stock: bool (default True)
#    - quantity: int (default 0, must be >= 0)
#    - tags: list[str] (default empty list)
#
# 3. ProductResponse (BaseModel):
#    - id: int
#    - All fields from ProductCreate
#    - created_at: str
#
# 4. ProductUpdate (BaseModel):
#    - All fields optional (for partial updates)
#    - Same validation rules as ProductCreate
#
# ENDPOINTS TO CREATE:
#
# POST   /products          -> Create a product (validate with ProductCreate)
# GET    /products          -> List all products
# GET    /products/{id}     -> Get one product (404 if not found)
# PUT    /products/{id}     -> Update a product (validate with ProductUpdate)
# DELETE /products/{id}     -> Delete a product
#
# BONUS:
# GET /products/search?category=<cat>&min_price=<min>&max_price=<max>
#   -> Filter products by category and/or price range
#
# To test:
#   1. Run: uvicorn challenge_05:app --reload
#   2. Open http://127.0.0.1:8000/docs
#   3. Try creating products with valid and invalid data!

# Install: pip install fastapi uvicorn pydantic

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime

app = FastAPI(title="Product Catalog API")


# ---- Define your models here ----

# class Category(BaseModel):
#     YOUR CODE HERE

# class ProductCreate(BaseModel):
#     YOUR CODE HERE

# class ProductResponse(BaseModel):
#     YOUR CODE HERE

# class ProductUpdate(BaseModel):
#     YOUR CODE HERE


# ---- In-memory storage ----
products_db: list[dict] = []
next_id = 1


# ---- Define your endpoints here ----

# POST /products
# YOUR CODE HERE

# GET /products
# YOUR CODE HERE

# GET /products/{product_id}
# YOUR CODE HERE

# PUT /products/{product_id}
# YOUR CODE HERE

# DELETE /products/{product_id}
# YOUR CODE HERE

# BONUS: GET /products/search
# YOUR CODE HERE


# ---- Run ----
if __name__ == "__main__":
    import uvicorn
    print("Product Catalog API running!")
    print("Docs: http://127.0.0.1:8000/docs")
    uvicorn.run("challenge_05:app", host="127.0.0.1", port=8000, reload=True)
