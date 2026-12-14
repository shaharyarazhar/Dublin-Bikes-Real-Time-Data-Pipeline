
import sqlite3
import pandas as pd


def save_observations(df, db_path):

    with sqlite3.connect(db_path) as conn:

        df.to_sql(
            "station_observations",
            conn,
            if_exists="append",
            index=False
        )

    return len(df)


def get_observations(db_path):

    with sqlite3.connect(db_path) as conn:

        return pd.read_sql_query(
            "SELECT * FROM station_observations",
            conn
        )
