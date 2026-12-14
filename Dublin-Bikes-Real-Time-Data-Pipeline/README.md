
# Dublin Bikes Real-Time Data Acquisition and Analytics Pipeline

## 1. Project Overview

This project develops a Python-based real-time data acquisition and analytics pipeline using the Dublin Bikes API.

The system collects live bicycle station information, processes and transforms the data, stores historical observations in an SQLite database, and performs descriptive data analysis.

The project demonstrates practical Programming for Data Analytics concepts, including API integration, data preprocessing, database management, time-series data collection, data analysis, visualisation and software testing.

## 2. Project Objectives

- Access real-time Dublin Bikes station information through an API.
- Acquire and store JSON data.
- Clean and preprocess collected data.
- Calculate bicycle availability percentages.
- Identify peak-hour periods.
- Store historical observations in SQLite.
- Analyse station availability over time.
- Calculate rolling averages.
- Generate analytical charts and reports.
- Implement unit and integration testing.

## 3. Data Source

Primary data source:

JCDecaux Dublin Bikes API

API endpoint:

https://api.jcdecaux.com/vls/v1/stations

Data includes:

- Station ID
- Station name
- Station address
- Available bikes
- Available bike stands
- Total station capacity
- Station status
- Latitude and longitude

The API requires a developer API key.

## 4. Technologies Used

- Python
- Google Colab
- Requests
- Pandas
- NumPy
- SQLite
- Matplotlib
- Pytest
- GitHub

## 5. System Architecture

1. Data acquisition from Dublin Bikes API.
2. JSON data retrieval.
3. Data cleaning and preprocessing.
4. Feature extraction and transformation.
5. SQLite database storage.
6. Historical data collection.
7. Descriptive data analysis.
8. Data visualisation.
9. Unit and integration testing.

## 6. Data Processing

The pipeline performs:

- Missing-value handling.
- Duplicate removal.
- Data type conversion.
- Invalid record validation.
- Bike availability percentage calculation.
- Peak-hour identification.
- Availability categorisation.
- Rolling average calculation.

## 7. Database

Database: SQLite

Main table: station_observations

The table stores station information and timestamped historical observations.

## 8. Testing

The project uses Pytest for:

- Data cleaning tests.
- Availability calculation tests.
- Station classification tests.
- Database insertion and retrieval tests.
- API-to-database integration tests.

## 9. Project Structure

```text
Dublin-Bikes-Real-Time-Data-Pipeline/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── database/
│   └── dublin_bikes.db
│
├── notebooks/
│   └── Dublin_Bikes_Real_Time_Data_Pipeline.ipynb
│
├── src/
│   ├── __init__.py
│   ├── data_processing.py
│   └── database.py
│
├── tests/
│   ├── test_data_processing.py
│   ├── test_database.py
│   └── test_api_integration.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

## 10. Limitations

- The API provides current station information rather than a complete historical archive.
- Historical trends depend on regular data collection.
- Google Colab sessions may disconnect.
- API access depends on valid credentials and service availability.

## 11. Conclusion

This project demonstrates an end-to-end Programming for Data Analytics pipeline using real-world Dublin Bikes API data.

It combines automated data acquisition, preprocessing, transformation, database storage, historical analysis, visualisation and software testing.
