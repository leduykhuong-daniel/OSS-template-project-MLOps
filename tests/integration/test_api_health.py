"""Integration tests for API health and multi-model endpoints."""

import pytest
from fastapi.testclient import TestClient

from src.serving.api.main import app

client = TestClient(app)


def test_root_returns_200_and_metadata():
    """GET / returns 200 with message and version."""
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "message" in data
    assert "version" in data
    assert data.get("version") == "2.0.0"


def test_health_returns_200_and_healthy():
    """GET /api/v1/health returns 200 and status healthy."""
    response = client.get("/api/v1/health")
    assert response.status_code == 200
    data = response.json()
    assert data.get("status") == "healthy"


def test_list_models_returns_200_and_structure():
    """GET /api/v1/models returns 200 with models list or total."""
    response = client.get("/api/v1/models")
    assert response.status_code == 200
    data = response.json()
    assert "models" in data
    assert "total" in data
