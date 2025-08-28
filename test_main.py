from main import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200


def test_countries():
    response = client.get("/countries")
    assert response.status_code == 200
    assert sorted(response.json()) == ["England", "France", "Germany", "Italy", "Peru", "Portugal", "Spain"]
    def test_cities_spain():
        """
        Test the /countries/Spain/cities endpoint.

        This test verifies that the endpoint returns a list of cities for Spain.
        If Spain is not present in the data, it expects an empty list.
        """
        response = client.get("/countries/Spain/cities")
        assert response.status_code == 200
        # The expected cities should match the data in weather.json.
        # Example: ["Madrid", "Barcelona", "Valencia"]
        # If Spain is not present, expect []
        cities = response.json()
        assert isinstance(cities, list)
        # Edge case: If Spain is present, check for known cities.
        # If not, ensure the list is empty.
        if "Spain" in [country for country in client.get("/countries").json()]:
            assert len(cities) > 0  # Spain should have at least one city
        else:
            assert cities == []