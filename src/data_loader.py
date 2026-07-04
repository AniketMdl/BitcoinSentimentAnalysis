import pandas as pd


def load_datasets():
    """
    Load the historical trader data and Fear & Greed Index datasets.

    Returns:
        tuple: (historical_data, fear_greed_data)
    """

    try:
        historical_data = pd.read_csv("data/historical_data.csv")
        fear_greed_data = pd.read_csv("data/fear_greed_index.csv")

        print("✅ Datasets loaded successfully!")

        return historical_data, fear_greed_data

    except FileNotFoundError as e:
        print(f"❌ File not found: {e}")
        return None, None

    except Exception as e:
        print(f"❌ Error loading datasets: {e}")
        return None, None