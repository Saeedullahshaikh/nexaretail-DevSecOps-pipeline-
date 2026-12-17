"""Tests for NexaRetail API endpoints and validation."""

from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_endpoint_returns_healthy() -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_info_endpoint_returns_application_metadata() -> None:
    response = client.get("/info")
    assert response.status_code == 200
    body = response.json()
    assert body["name"]
    assert body["version"] == "0.1.0"
    assert body["environment"] in {"development", "test", "staging", "production"}


def test_validation_endpoint_accepts_valid_payload() -> None:
    response = client.post(
        "/api/v1/validate",
        json={"customer_id": "customer_123", "quantity": 4},
    )
    assert response.status_code == 200
    assert response.json() == {
        "accepted": True,
        "customer_id": "customer_123",
        "quantity": 4,
    }


def test_validation_endpoint_rejects_invalid_quantity() -> None:
    response = client.post(
        "/api/v1/validate",
        json={"customer_id": "customer_123", "quantity": 0},
    )
    assert response.status_code == 422


def test_validation_endpoint_rejects_unknown_fields() -> None:
    response = client.post(
        "/api/v1/validate",
        json={"customer_id": "customer_123", "quantity": 1, "is_admin": True},
    )
    assert response.status_code == 422
