from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "healthy"}


def test_info():
    response = client.get("/info")
    assert response.status_code == 200
    assert response.json()["service"] == "nexaretail-orders-api"


def test_order_created():
    response = client.post(
        "/orders",
        json={"customer_id": "cust-101", "item_sku": "SKU-RED-01", "quantity": 2},
    )
    assert response.status_code == 201
    assert response.json()["status"] == "accepted"


def test_invalid_quantity():
    response = client.post(
        "/orders",
        json={"customer_id": "cust-101", "item_sku": "SKU-RED-01", "quantity": 0},
    )
    assert response.status_code == 422


def test_blocked_sku():
    response = client.post(
        "/orders",
        json={"customer_id": "cust-101", "item_sku": "BLOCKED-SKU", "quantity": 1},
    )
    assert response.status_code == 422
