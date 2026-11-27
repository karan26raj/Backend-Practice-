from fastapi.testclient import TestClient
from main import app

client=TestClient(app)

def test_health_check():
    response=client.get("/health")
    assert response.status_code==200
    assert response.json()=={
        "status":"ok"
    }

def test_get_product():
    response=client.get("/products/101")
    assert response.status_code==200
    assert response.json()["product_id"]==101

def test_invalid_product():
    response=client.get("/products/abc")
    assert response.status_code==422

def test_invalid_http_method():
    response=client.post("/products/101")
    assert response.status_code==405

def test_nonexisting_route():
    response=client.get("/customers/101")
    assert response.status_code==404