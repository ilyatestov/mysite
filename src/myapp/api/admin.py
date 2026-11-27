"""
Admin API endpoints
"""
from fastapi import APIRouter

router = APIRouter(prefix="/admin", tags=["admin"])

@router.get("/")
async def read_admin():
    """Admin endpoint"""
    return {"message": "Admin endpoint"}