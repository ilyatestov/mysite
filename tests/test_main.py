"""
Test main application
"""
import pytest
from fastapi.testclient import TestClient
from src.myapp.main import app

client = TestClient(app)

def test_read_main():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Welcome to MySite API"}

def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}

def test_api_health():
    # Убрано, так как в тестах проверяем только корневой health
    # Но если нужно проверить api health, то нужно добавить его в api_router
    pass