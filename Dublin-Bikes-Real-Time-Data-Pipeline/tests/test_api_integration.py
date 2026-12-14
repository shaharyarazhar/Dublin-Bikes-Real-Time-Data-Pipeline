
import pandas as pd
import requests

from src.data_processing import calculate_availability
from src.database import save_observations, get_observations


def test_api_response_to_database(tmp_path, monkeypatch):

    # Simulated API response
    sample_response = [
        {
            "number": 101,
            "name": "Test Station",
            "bike_stands": 20,
            "available_bikes": 10,
            "available_bike_stands": 10,
            "position": {"lat": 53.35, "lng": -6.26}
        }
    ]

    class MockResponse:

        def raise_for_status(self):
            pass

        def json(self):
            return sample_response

    def mock_get(*args, **kwargs):
        return MockResponse()

    monkeypatch.setattr(requests, "get", mock_get)

    # Acquire simulated API data
    response = requests.get("https://example.test/api")
    data = response.json()

    # Transform JSON
    df = pd.json_normalize(data)

    df = df.rename(columns={
        "position.lat": "latitude",
        "position.lng": "longitude"
    })

    df = df.rename(columns={
        "number": "station_number",
        "name": "station_name",
        "bike_stands": "total_capacity"
    })

    df["availability_rate"] = (
        df["available_bikes"] /
        df["total_capacity"]
    ) * 100

    df["collected_at"] = "2026-12-14T10:00:00+00:00"

    db_path = str(tmp_path / "integration.db")

    # Store in SQLite
    save_observations(df, db_path)

    # Retrieve and verify
    result = get_observations(db_path)

    assert len(result) == 1
    assert result["station_name"].iloc[0] == "Test Station"
    assert result["availability_rate"].iloc[0] == 50.0
