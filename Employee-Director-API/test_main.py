from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"message": "Healthy"}


def test_employee_detail():
    response = client.get("/employees/101")
    assert response.status_code == 200
    assert response.json() == {
        "employee_id": 101,
        "name": "Karan",
        "department": "Engineering",
        "status": "Active",
    }


def test_invalid_input():
    response = client.get("/employees/abc")
    assert response.status_code == 422


def test_unknown_request():
    response = client.post("/employees/101")
    assert response.status_code == 405


def test_unknown_path():
    response = client.get("/department/101")
    assert response.status_code == 404
