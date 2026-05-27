import os
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel
import httpx

app = FastAPI(title="Order Service")

PRODUCT_SERVICE_URL = os.getenv("PRODUCT_SERVICE_URL")
DISCOUNT_SERVICE_URL = os.getenv("DISCOUNT_SERVICE_URL")

# By-design проверка конфигурации
if not PRODUCT_SERVICE_URL:
    raise RuntimeError("Configuration error: PRODUCT_SERVICE_URL is not set")
if not DISCOUNT_SERVICE_URL:
    raise RuntimeError("Configuration error: DISCOUNT_SERVICE_URL is not set")

class OrderRequest(BaseModel):
    product_id: int
    quantity: int
    promo_code: str | None = None

class OrderResponse(BaseModel):
    product_id: int
    quantity: int
    price_per_unit: float
    original_sum: float
    discount_percent: float
    discount_amount: float
    final_sum: float
    discount_reason: str

@app.post("/orders", response_model=OrderResponse)
async def create_order(req: OrderRequest):
    async with httpx.AsyncClient() as client:
        # 1. Запрос к Product Service
        try:
            prod_resp = await client.get(f"{PRODUCT_SERVICE_URL}/products/{req.product_id}")
            if prod_resp.status_code == 404:
                raise HTTPException(status_code=404, detail="Product not found")
            prod_resp.raise_for_status()
            product_data = prod_resp.json()
        except httpx.RequestError as exc:
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail=f"Product Service is unavailable: {exc}"
            )

        price = product_data["price"]

        # 2. Запрос к Discount Service
        discount_req_body = {
            "product_id": req.product_id,
            "quantity": req.quantity,
            "price": price,
            "promo_code": req.promo_code
        }
        try:
            disc_resp = await client.post(
                f"{DISCOUNT_SERVICE_URL}/discounts/calculate",
                json=discount_req_body
            )
            disc_resp.raise_for_status()
            discount_data = disc_resp.json()
        except httpx.RequestError as exc:
            raise HTTPException(
                status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
                detail=f"Discount Service is unavailable: {exc}"
            )

    # Расчёт финальной стоимости
    discount_percent = discount_data["discount_percent"]
    reason = discount_data["reason"]

    original_sum = price * req.quantity
    discount_amount = original_sum * (discount_percent / 100.0)
    final_sum = original_sum - discount_amount

    return OrderResponse(
        product_id=req.product_id,
        quantity=req.quantity,
        price_per_unit=price,
        original_sum=round(original_sum, 2),
        discount_percent=discount_percent,
        discount_amount=round(discount_amount, 2),
        final_sum=round(final_sum, 2),
        discount_reason=reason
    )