import time

from fastapi import FastAPI, Request

app = FastAPI()


@app.get("/health")
def health_check():
    return {"message": "Healthy"}


@app.get("/employees/{employee_id}")
def get_employee(employee_id: int) -> dict:
    return {
        "employee_id": employee_id,
        "name": "Karan",
        "department": "Engineering",
        "status": "Active",
    }


@app.middleware("http")
async def trace_request(request: Request, call_next):
    start_time = time.perf_counter()
    response = await call_next(request)
    duration = time.perf_counter() - start_time
    return response
