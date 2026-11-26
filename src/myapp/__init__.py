"""
MySite application package
"""
__version__ = "0.1.0"
__author__ = "MySite Team"

# Импорты для удобства
from .main import app, templates
from .core.config import settings
from .core.database import engine, Base
from .models import *
from .api import api_router

__all__ = [
    "app",
    "templates",
    "settings",
    "engine",
    "Base",
    "api_router"
]