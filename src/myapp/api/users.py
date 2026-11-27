"""
Users API endpoints
"""
from fastapi import APIRouter

router = APIRouter(prefix="/users", tags=["users"])

@router.get("/")
async def read_users():
    """Get all users"""
    return {"message": "Users endpoint"}

@router.get("/{user_id}")
async def read_user(user_id: int):
    """Get user by ID"""
    return {"message": f"User {user_id} info"}