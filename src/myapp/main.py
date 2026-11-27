"""
Main application entry point
"""
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from contextlib import asynccontextmanager
import logging

from .api import api_router
from .core.config import settings
from .core.database import engine, Base

# Настройка логирования
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Создание таблиц при старте
Base.metadata.create_all(bind=engine)

@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifecycle manager for the application"""
    logger.info("Starting up MySite application")
    yield
    logger.info("Shutting down MySite application")

# Создание FastAPI приложения
app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
    lifespan=lifespan
)

# Подключение роутеров
app.include_router(api_router, prefix=settings.API_V1_STR)

# Подключение статических файлов
app.mount("/static", StaticFiles(directory="src/myapp/static"), name="static")

# Инициализация шаблонов
templates = Jinja2Templates(directory="src/myapp/templates")

# Добавим health check на уровне приложения
@app.get("/health")
async def health_check():
    return {"status": "healthy"}

@app.get("/")
async def root():
    return {"message": "Welcome to MySite API"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)