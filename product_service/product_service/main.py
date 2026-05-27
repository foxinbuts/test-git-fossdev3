# product_service/product_service/main.py
from fastapi import FastAPI, HTTPException

app = FastAPI(title="Product Service")

# Простая база данных в памяти для демонстрации
PRODUCTS = {
    1: {"id": 1, "name": "Classic T-Shirt", "price": 19.99},
    2: {"id": 2, "name": "Jeans", "price": 49.99},
}


@app.get("/")
def read_root():
    return {"status": "ok", "service": "product-service"}


@app.get("/health")
def health_check():
    # Эндпоинт для проверки статуса сервиса
    return {"status": "healthy"}


@app.get("/products/{product_id}")
def get_product(product_id: int):
    # Метод, который, скорее всего, запрашивает order_service
    product = PRODUCTS.get(product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product
