
import pandas as pd

from src.database import (
    save_observations,
    get_observations
)


def test_database_insert_and_retrieve(tmp_path):

    # Temporary database for testing
    db_path = str(tmp_path / "test_bikes.db")

    # Sample observation
    sample_df = pd.DataFrame({
        "station_number": [1, 2],
        "station_name": ["Station A", "Station B"],
        "available_bikes": [10, 15],
        "availability_rate": [50.0, 75.0],
        "collected_at": [
            "2026-12-14T10:00:00+00:00",
            "2026-12-14T10:00:00+00:00"
        ]
    })

    # Save records
    inserted = save_observations(
        sample_df,
        db_path
    )

    assert inserted == 2

    # Retrieve records
    result = get_observations(db_path)

    assert len(result) == 2
    assert result["station_name"].iloc[0] == "Station A"
