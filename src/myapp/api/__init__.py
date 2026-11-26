"""
API routers package init file
"""
from fastapi import APIRouter
from . import auth, users, messages, blog, shop, admin

api_router = APIRouter(prefix="/api/v1")

# Подключение роутеров
api_router.include_router(auth.router, tags=["auth"])
api_router.include_router(users.router, prefix="/users", tags=["users"])
api_router.include_router(messages.router, prefix="/messages", tags=["messages"])
api_router.include_router(blog.router, prefix="/blog", tags=["blog"])
api_router.include_router(shop.router, prefix="/shop", tags=["shop"])
api_router.include_router(admin.router, prefix="/admin", tags=["admin"])

# Добавим health check
@api_router.get("/health")
async def health_check():
    return {"status": "healthy"}