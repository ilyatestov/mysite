"""
Shop API endpoints
"""
from fastapi import APIRouter

router = APIRouter(prefix="/shop", tags=["shop"])

@router.get("/")
async def read_products():
    """Get all products"""
    return {"message": "Shop products endpoint"}

@router.get("/{product_id}")
async def read_product(product_id: int):
    """Get product by ID"""
    return {"message": f"Product {product_id} info"}