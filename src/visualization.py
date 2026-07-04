import os
import matplotlib.pyplot as plt

def plot_average_pnl_by_sentiment(merged_data):

    avg_pnl = merged_data.groupby("classification")["Closed PnL"].mean()

    os.makedirs("output/charts", exist_ok=True)

    plt.figure(figsize=(8,5))
    avg_pnl.plot(kind="bar")

    plt.title("Average Closed PnL by Market Sentiment")
    plt.xlabel("Market Sentiment")
    plt.ylabel("Average Closed PnL")

    plt.tight_layout()

    plt.savefig("output/charts/average_pnl_by_sentiment.png")

    plt.close()

    print("Chart created successfully!")