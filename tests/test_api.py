from fastapi.testclient import TestClient
from main import app

client = TestClient(app)


def test_home_endpoint():

    response = client.get("/")

    assert response.status_code == 200


def test_get_incidents():

    response = client.get("/incidents")

    assert response.status_code == 200

    data = response.json()

    assert "incidents" in data


def test_invalid_incident():

    response = client.post(
        "/incidents",
        json={
            "rule_name": "Test Failure",
            "severity": "BANANA",
            "frequency_status": "NORMAL",
            "escalation_status": "NORMAL",
            "occurrence_count": 1
        }
    )

    assert response.status_code == 422


def test_nonexistent_incident():

    response = client.get("/incidents/INC-999999")

    assert response.status_code == 404
    
