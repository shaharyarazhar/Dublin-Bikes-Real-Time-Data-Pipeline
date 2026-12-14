
import pandas as pd


def clean_station_data(df):

    clean_df = df.copy()

    clean_df = clean_df.drop_duplicates(
        subset=["number"]
    )

    numeric_columns = [
        "number",
        "bike_stands",
        "available_bike_stands",
        "available_bikes",
        "latitude",
        "longitude"
    ]

    for column in numeric_columns:
        clean_df[column] = pd.to_numeric(
            clean_df[column],
            errors="coerce"
        )

    required_columns = [
        "number",
        "bike_stands",
        "available_bikes",
        "available_bike_stands"
    ]

    clean_df = clean_df.dropna(
        subset=required_columns
    )

    clean_df = clean_df[
        (clean_df["bike_stands"] > 0) &
        (clean_df["available_bikes"] >= 0) &
        (clean_df["available_bikes"] <= clean_df["bike_stands"]) &
        (clean_df["available_bike_stands"] >= 0) &
        (clean_df["available_bike_stands"] <= clean_df["bike_stands"])
    ]

    return clean_df.reset_index(drop=True)


def calculate_availability(df):

    result = df.copy()

    result["availability_rate"] = (
        result["available_bikes"] /
        result["bike_stands"]
    ) * 100

    result["availability_rate"] = (
        result["availability_rate"].round(2)
    )

    return result


def classify_availability(rate):

    if rate < 20:
        return "Low Availability"

    elif rate < 50:
        return "Medium Availability"

    else:
        return "High Availability"
