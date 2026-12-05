import sys
import os
from unittest.mock import patch, AsyncMock
from fastapi.testclient import TestClient

from main import app

client = TestClient(app)

@patch("httpx.AsyncClient.get")
def test_send_receipt_unpaid(mock_get):
    # Подменяем ответ от payment-service на статус PENDING
    mock_get.return_value = AsyncMock(status_code=200, json=lambda: {"status": "PENDING"})

    payload = {"clientId": "c-2", "orderId": "o-2", "paymentId": "pay-123", "amount": 100}
    response = client.post("/api/notifications/receipt", json=payload)

    assert response.status_code == 400
    assert response.json()["detail"] == "Cannot send receipt for unpaid order"

@patch("httpx.AsyncClient.get")
def test_send_receipt_paid(mock_get):
    # Подменяем ответ от payment-service на статус PAID
    mock_get.return_value = AsyncMock(status_code=200, json=lambda: {"status": "PAID"})

    payload = {"clientId": "c-2", "orderId": "o-2", "paymentId": "pay-123", "amount": 100}
    response = client.post("/api/notifications/receipt", json=payload)

    assert response.status_code == 200