import pytest
from fastapi.testclient import TestClient
from webapp.main import app

client = TestClient(app)

def test_root_redirect():
    response = client.get("/")
    assert response.status_code == 302
    assert response.headers["location"] == "/docs"

def test_countries_list():
    response = client.get("/countries")
    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) > 0

def test_monthly_average_valid():
    # Adjust these values to match your weather.json
    countries = response = client.get("/countries").json()
    country = countries[0]
    cities = list(app.data[country].keys()) if hasattr(app, 'data') else list(client.get(f"/countries/{country}").json().keys())
    city = cities[0]
    months = list(app.data[country][city].keys()) if hasattr(app, 'data') else ["January"]
    month = months[0]
    response = client.get(f"/countries/{country}/{city}/{month}")
    assert response.status_code == 200
    assert isinstance(response.json(), (dict, float, int, str))

def test_monthly_average_invalid_country():
    response = client.get("/countries/Atlantis/Paris/January")
    assert response.status_code in (404, 500)

def test_monthly_average_invalid_city():
    response = client.get("/countries/France/Nowhere/January")
    assert response.status_code in (404, 500)

def test_monthly_average_invalid_month():
    response = client.get("/countries/France/Paris/Smarch")
    assert response.status_code in (404, 500)

def test_monthly_average_missing_params():
    response = client.get("/countries/France/Paris")
    assert response.status_code == 404
