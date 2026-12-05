import sys
import os
from fastapi.testclient import TestClient

from main import app

client = TestClient(app)

def test_complaint_flow():
    res = client.post("/api/complaints", json={"orderId": "o-3", "reason": "Bad quality"})
    assert res.status_code == 200
    c_id = res.json()["complaintId"]

    reject_res = client.post(f"/api/complaints/{c_id}/reject", json={"reason": "Client is wrong"})
    assert reject_res.status_code == 200
    assert reject_res.json()["status"] == "REJECTED"