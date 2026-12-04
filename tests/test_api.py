import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.logic import calculate_remaining_budget

client = TestClient(app)

# UNIT TESTS (Business Logic)
def test_calculate_remaining_budget():
    assert calculate_remaining_budget(500.0, [100.0, 50.5]) == 349.5

def test_negative_allowance_raises_error():
    with pytest.raises(ValueError):
        calculate_remaining_budget(-100.0, [20.0])

# INTEGRATION TESTS (API Endpoints)
def test_health_endpoint():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"

def test_create_and_get_expense():
    post_res = client.post("/api/expenses", json={"title": "Fare", "amount": 30.0})
    assert post_res.status_code == 201
    assert post_res.json()["title"] == "Fare"

    get_res = client.get("/api/expenses")
    assert get_res.status_code == 200
    assert get_res.json()["count"] >= 2