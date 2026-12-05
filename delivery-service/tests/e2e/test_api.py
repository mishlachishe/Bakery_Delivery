import sys
import os
from unittest.mock import patch, MagicMock
from fastapi.testclient import TestClient


from main import app

client = TestClient(app)

@patch("httpx.AsyncClient.get")
def test_create_delivery_api(mock_get):
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = {"deliveryAddress": "E2E Address"}
    mock_get.return_value = mock_response

    payload = {"orderId": "ord-test-123", "courierId": "courier-e2e"}
    response = client.post("/api/deliveries", json=payload)
    
    assert response.status_code == 200
    body = response.json()
    assert body["address"] == "E2E Address"
    assert body["status"] == "COURIER_ASSIGNED"