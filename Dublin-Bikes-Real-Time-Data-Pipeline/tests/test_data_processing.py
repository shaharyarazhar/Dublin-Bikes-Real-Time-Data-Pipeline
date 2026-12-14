
import pandas as pd

from src.data_processing import (
    clean_station_data,
    calculate_availability,
    classify_availability
)


def sample_data():

    return pd.DataFrame({
        "number": [1, 2, 2, 3],
        "name": ["Station A", "Station B", "Station B", "Station C"],
        "bike_stands": [20, 30, 30, 0],
        "available_bikes": [10, 15, 15, 5],
        "available_bike_stands": [10, 15, 15, 0],
        "latitude": [53.35, 53.36, 53.36, 53.37],
        "longitude": [-6.26, -6.27, -6.27, -6.28]
    })


def test_duplicate_removal():

    result = clean_station_data(sample_data())

    assert result["number"].nunique() == len(result)


def test_invalid_capacity_removal():

    result = clean_station_data(sample_data())

    assert (result["bike_stands"] > 0).all()


def test_availability_calculation():

    df = pd.DataFrame({
        "available_bikes": [10],
        "bike_stands": [20]
    })

    result = calculate_availability(df)

    assert result["availability_rate"].iloc[0] == 50.0


def test_low_availability():

    assert classify_availability(10) == "Low Availability"


def test_medium_availability():

    assert classify_availability(30) == "Medium Availability"


def test_high_availability():

    assert classify_availability(75) == "High Availability"
