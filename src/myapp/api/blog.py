"""
Blog API endpoints
"""
from fastapi import APIRouter

router = APIRouter(prefix="/blog", tags=["blog"])

@router.get("/")
async def read_posts():
    """Get all posts"""
    return {"message": "Blog posts endpoint"}

@router.get("/{post_id}")
async def read_post(post_id: int):
    """Get post by ID"""
    return {"message": f"Post {post_id} info"}