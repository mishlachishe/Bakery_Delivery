from fastapi.testclient import TestClient
from main import app  # Импортируем твое FastAPI приложение

# Создаем тестовый клиент
client = TestClient(app)

def test_payment_flow():
    # Теперь используем client.post вместо requests.post
    res = client.post("/api/payments/invoice", json={"orderId": "o-1", "amount": 300})
    assert res.status_code == 200
    payment_id = res.json()["paymentId"]
    
    pay_res = client.post(f"/api/payments/{payment_id}/pay")
    assert pay_res.status_code == 200
    assert pay_res.json()["status"] == "PAID"
    
    # Выводим результат в консоль для логов
    print(pay_res.json())