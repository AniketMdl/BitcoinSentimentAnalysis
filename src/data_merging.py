import pandas as pd

def merge_datasets(historical_data, fear_greed_data):
    merged_data = pd.merge(
        historical_data,
        fear_greed_data,
        on="date",
        how="left"
    )

    print("Datasets merged successfully!")

    return merged_data