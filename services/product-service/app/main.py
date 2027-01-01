from fastapi import FastAPI, HTTPException

app = FastAPI(title="Product Service", version="1.0.0")

PRODUCTS = {
    1: {"id": 1, "name": "Laptop Pro", "price": 1299.99},
    2: {"id": 2, "name": "Mechanical Keyboard", "price": 149.99},
    3: {"id": 3, "name": "4K Monitor", "price": 399.99},
}

@app.get("/health")
def health_check():
    return {"status": "healthy", "service": "product-service"}

@app.get("/products")
def list_products():
    return list(PRODUCTS.values())

@app.get("/products/{product_id}")
def get_product(product_id: int):
    product = PRODUCTS.get(product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product