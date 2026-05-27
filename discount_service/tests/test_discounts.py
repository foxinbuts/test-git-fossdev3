# discount_service/tests/test_discounts.py
from fastapi.testclient import TestClient
from discount_service.main import app

client = TestClient(app)

def test_no_discount():
    # Обычный сценарий без промокода и малым количеством
    payload = {
        "product_id": 1,
        "quantity": 2,
        "price": 100.0,
        "promo_code": None
    }
    response = client.post("/discounts/calculate", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["discount_percent"] == 0.0
    assert data["reason"] == "No discount applied"

def test_bulk_discount():
    # Оптовая скидка при покупке от 5 единиц
    payload = {
        "product_id": 1,
        "quantity": 5,
        "price": 100.0,
        "promo_code": None
    }
    response = client.post("/discounts/calculate", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["discount_percent"] == 15.0
    assert "Bulk discount applied" in data["reason"]

def test_promo_code_fallback():
    # Проверка работы локального fallback-промокода
    payload = {
        "product_id": 1,
        "quantity": 2,
        "price": 100.0,
        "promo_code": "STUDENT10"
    }
    response = client.post("/discounts/calculate", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["discount_percent"] == 10.0
    assert "Student promo code applied" in data["reason"]

def test_invalid_request_schema():
    # Тест на некорректные входные данные (By-design проверка падения)
    payload = {
        "product_id": "not-an-integer",  # Передаем строку вместо числа
        "quantity": 2,
        "price": 100.0
    }
    response = client.post("/discounts/calculate", json=payload)
    # FastAPI должен автоматически вернуть ошибку валидации 422
    assert response.status_code == 422