from fastapi.testclient import TestClient
from unittest.mock import patch

from main import app

client = TestClient(app)


def test_dashboard():
    response = client.get("/")

    assert response.status_code == 200


@patch("main.run_query")
def test_summary(mock_query):
    mock_query.return_value = [
        {
            "total_records": 1000,
            "total_routes": 10,
            "average_delay": 2.5,
            "last_updated": None
        }
    ]

    response = client.get("/api/summary")

    assert response.status_code == 200
    assert response.json()["total_records"] == 1000
    assert response.json()["total_routes"] == 10


@patch("main.run_query")
def test_routes(mock_query):
    mock_query.return_value = [
        {
            "route_id": "102",
            "total_records": 100,
            "average_delay": 2.5,
            "maximum_delay": 300
        }
    ]

    response = client.get("/api/routes")

    assert response.status_code == 200
    assert response.json()[0]["route_id"] == "102"


@patch("main.run_query")
def test_route_not_found(mock_query):
    mock_query.return_value = []

    response = client.get("/api/routes/999999")

    assert response.status_code == 404


@patch("main.run_query")
def test_history(mock_query):
    mock_query.return_value = []

    response = client.get("/api/history?hours=24")

    assert response.status_code == 200


def test_invalid_history_range():
    response = client.get("/api/history?hours=999")

    assert response.status_code == 422


def test_api_documentation():
    response = client.get("/docs")

    assert response.status_code == 200