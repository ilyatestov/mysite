"""
Messages API endpoints
"""
from fastapi import APIRouter

router = APIRouter(prefix="/messages", tags=["messages"])

@router.get("/")
async def read_messages():
    """Get all messages"""
    return {"message": "Messages endpoint"}

@router.get("/{message_id}")
async def read_message(message_id: int):
    """Get message by ID"""
    return {"message": f"Message {message_id} info"}