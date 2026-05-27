import os
from fastapi import FastAPI
from pydantic import BaseModel
import redis

app = FastAPI(title="Discount Service")

# Инициализация Redis, если задана переменная окружения
redis_url = os.getenv("REDIS_URL")
r = None
if redis_url:
    try:
        r = redis.from_url(redis_url, decode_responses=True)
        # Наполняем тестовыми данными, если пусто
        if not r.exists("promo:STUDENT10"):
            r.set("promo:STUDENT10", "10")
        if not r.exists("promo:WELCOME20"):
            r.set("promo:WELCOME20", "20")
    except Exception as e:
        print(f"Failed to connect to Redis: {e}")

class DiscountRequest(BaseModel):
    product_id: int
    quantity: int
    price: float
    promo_code: str | None = None

class DiscountResponse(BaseModel):
    discount_percent: float
    reason: str

@app.post("/discounts/calculate", response_model=DiscountResponse)
def calculate_discount(req: DiscountRequest):
    # 1. Проверка промокода через Redis или fallback на локальные условия
    if req.promo_code:
        if r:
            try:
                val = r.get(f"promo:{req.promo_code.upper()}")
                if val:
                    return DiscountResponse(
                        discount_percent=float(val),
                        reason=f"Promo code {req.promo_code} applied via Redis"
                    )
            except Exception as e:
                print(f"Redis fallback activated due to: {e}")
        
        # Локальный fallback
        if req.promo_code.upper() == "STUDENT10":
            return DiscountResponse(discount_percent=10.0, reason="Student promo code applied")
        elif req.promo_code.upper() == "WELCOME20":
            return DiscountResponse(discount_percent=20.0, reason="Welcome promo code applied")

    # 2. Оптовая скидка при покупке от 5 единиц товара
    if req.quantity >= 5:
        return DiscountResponse(discount_percent=15.0, reason="Bulk discount applied (quantity >= 5)")

    return DiscountResponse(discount_percent=0.0, reason="No discount applied")