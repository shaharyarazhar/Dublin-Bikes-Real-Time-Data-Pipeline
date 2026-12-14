
# Testing Documentation

## Unit Testing

Unit tests verify individual Python functions.

Tests include:

- Duplicate station removal.
- Invalid capacity removal.
- Bike availability calculations.
- Station availability classification.

## Database Integration Testing

Database tests verify:

- SQLite database creation.
- Record insertion.
- Record retrieval.
- Stored data validation.

## API Integration Testing

The API integration test uses a simulated API response to verify the data acquisition, transformation and database storage workflow.

## Test Execution

Command:

python -m pytest tests/ -v

## Test Results

Record the actual number of passed and failed tests after execution.

Do not report tests as passed unless they have been successfully executed.
