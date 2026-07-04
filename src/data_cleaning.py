import pandas as pd


def clean_datasets(historical_data, fear_greed_data):
    """
    Cleans both datasets by:
    - Removing duplicate rows
    - Converting date columns to datetime
    - Creating a common 'date' column for merging

    Returns:
        historical_data, fear_greed_data
    """

    # Remove duplicate rows
    historical_data = historical_data.drop_duplicates()
    fear_greed_data = fear_greed_data.drop_duplicates()

    # Convert trader timestamp to datetime
    historical_data["Timestamp IST"] = pd.to_datetime(
        historical_data["Timestamp IST"],
        dayfirst=True
)


    # Create a date-only column
    historical_data["date"] = historical_data["Timestamp IST"].dt.date

    # Convert Fear & Greed date
    fear_greed_data["date"] = pd.to_datetime(
        fear_greed_data["date"]
    ).dt.date

    print("✅ Data cleaned successfully!")

    return historical_data, fear_greed_data