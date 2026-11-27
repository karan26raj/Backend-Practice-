from fastapi import FastAPI,Request
import time

print("1. Python Module execution started")

app=FastAPI()

print("2. FastAPI application created")

@app.get("/health")
def health_check():
    print("4. Health endpoint executed")
    return {"status": "ok"}

@app.get("/products/{product_id}")
def get_product(product_id: int):
    print(f"Product endpoint executed: {product_id}")

    print(f"Parameter type: {type(product_id)}")

    return {
        "product_id": product_id,
        "name": "Wireless Keyboard",
        "price": 2499
    }

@app.middleware("http")
async def trace_request(request: Request, call_next):

    print(f"Incoming request: {request.method} {request.url.path}")

    start_time = time.perf_counter()

    response = await call_next(request)

    duration = time.perf_counter() - start_time

    print(f"Response status: {response.status_code}")

    print(f"Processing time: {duration:.6f} seconds")

    return response
