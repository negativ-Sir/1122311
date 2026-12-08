"""Базовые проверки контрактов API и валидации входных данных."""
import os
os.environ["APP_ENV"] = "test"
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_swagger_schema_available():
    response = client.get("/openapi.json")
    assert response.status_code == 200
    schema = response.json()
    assert "/api/items/" in schema["paths"]
    assert "/api/rentals/" in schema["paths"]
    assert "/api/fines/" in schema["paths"]

def test_root_page_route_exists():
    # Проверяет наличие HTML-маршрута; для отображения каталога нужна работающая MongoDB.
    route_paths = {route.path for route in app.routes}
    assert "/" in route_paths
    assert "/rentals" in route_paths
    assert "/fines" in route_paths
