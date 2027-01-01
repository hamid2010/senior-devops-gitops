import os
import httpx
from fastapi import FastAPI, HTTPException

app = FastAPI(title="Order Service", version="1.0.0")

PRODUCT_SERVICE_URL = os.getenv("PRODUCT_SERVICE_URL", "http://product-service:8000")

@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "order-service"}

@app.post("/orders/{product_id}")
async def create_order(product_id: int, quantity: int = 1):
    async with httpx.AsyncClient() as client:
        try:
            resp = await client.get(f"{PRODUCT_SERVICE_URL}/products/{product_id}", timeout=5.0)
            resp.raise_for_status()
            product = resp.json()
        except httpx.HTTPStatusError as e:
            if e.response.status_code == 404:
                raise HTTPException(status_code=404, detail="Product not found in catalog")
            raise HTTPException(status_code=502, detail="Error communicating with product-service")
        except httpx.RequestError:
            raise HTTPException(status_code=503, detail="Product service unavailable")

    total_price = round(product["price"] * quantity, 2)
    return {
        "order_status": "confirmed",
        "product": product["name"],
        "quantity": quantity,
        "total_price": total_price
    }