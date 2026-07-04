from src.data_loader import load_datasets
from src.data_cleaning import clean_datasets
from src.data_merging import merge_datasets
from src.analysis import basic_analysis
import os
import matplotlib.pyplot as plt

# -----------------------------
# Coin Analysis Function
# -----------------------------
def coin_analysis(merged_data):

    print("\n" + "=" * 60)
    print("COIN ANALYSIS")
    print("=" * 60)

    print("\nTop 10 Most Traded Coins")
    print(
        merged_data["Coin"]
        .value_counts()
        .head(10)
    )

    print("\nTop 10 Coins by Total Closed PnL")
    print(
        merged_data.groupby("Coin")["Closed PnL"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )

    print("\nTop 10 Coins by Average Closed PnL")
    print(
        merged_data.groupby("Coin")["Closed PnL"]
        .mean()
        .sort_values(ascending=False)
        .head(10)
    )

    
# -----------------------------
# BUY vs SELL Analysis
# -----------------------------

def buy_sell_analysis(merged_data):

    print("\n" + "=" * 60)
    print("BUY vs SELL ANALYSIS")
    print("=" * 60)

    # Number of BUY and SELL trades
    print("\nTrade Count:")
    print(merged_data["Side"].value_counts())

    # Total Profit
    print("\nTotal Closed PnL:")
    print(
        merged_data.groupby("Side")["Closed PnL"]
        .sum()
        .sort_values(ascending=False)
    )

    # Average Profit
    print("\nAverage Closed PnL:")
    print(
        merged_data.groupby("Side")["Closed PnL"]
        .mean()
        .sort_values(ascending=False)
    )

    # Win Rate
    win_rate = (
        merged_data.assign(Win=merged_data["Closed PnL"] > 0)
        .groupby("Side")["Win"]
        .mean() * 100
    )

    print("\nWin Rate (%):")
    print(win_rate.round(2))
    
# -----------------------------
#TRADER PERFORMANCE ANALYSIS
# -----------------------------
    
def trader_analysis(merged_data):

    print("\n" + "=" * 60)
    print("TRADER PERFORMANCE ANALYSIS")
    print("=" * 60)

    # Top 10 profitable traders
    top_traders = (
        merged_data.groupby("Account")["Closed PnL"]
        .sum()
        .sort_values(ascending=False)
        .head(10)
    )
    print(top_traders)

    # Bottom 10 traders
    print("\nTop 10 Losing Traders")
    loss_per_trader = merged_data.groupby("Account")["Closed PnL"].sum()
    
    bottom_traders =(
        loss_per_trader[loss_per_trader < 0]
        .sort_values()
        .head(10)
    )
    
    print("\nTop 10 Losing Traders")
    print(bottom_traders)

    # Top traders by number of trades
    print("\nTop 10 Most Active Traders")
    active_traders = (
        merged_data["Account"]
        .value_counts()
        .head(10)
    )
    print(active_traders)
    
    
#------------------

def correlation_analysis(merged_data):

    print("\n" + "=" * 60)
    print("CORRELATION ANALYSIS")
    print("=" * 60)

    numeric_columns = [
        "Execution Price",
        "Size Tokens",
        "Size USD",
        "Closed PnL",
        "Fee"
    ]

    correlation = merged_data[numeric_columns].corr()

    print(correlation)


def main():

    # Step 1 - Load datasets
    historical_data, fear_greed_data = load_datasets()

    if historical_data is None or fear_greed_data is None:
        return

    # Step 2 - Clean datasets
    historical_data, fear_greed_data = clean_datasets(
        historical_data,
        fear_greed_data
    )

    # Step 3 - Merge datasets
    merged_data = merge_datasets(
        historical_data,
        fear_greed_data
    )

    # Step 4 - Save merged dataset
    merged_data.to_csv("output/merged_data.csv", index=False)

    print("\nMerged Dataset Shape:")
    print(merged_data.shape)

    print("\nMerged Dataset Preview:")
    print(merged_data.head())

    print("\nMerged Dataset Columns:")
    print(merged_data.columns.tolist())

    print("\nSentiment Distribution:")
    print(merged_data["classification"].value_counts())

    print("\nMissing Values After Merge:")
    print(merged_data.isnull().sum())

    # Step 5 - Basic Analysis
    basic_analysis(merged_data)

    # Step 6 - Coin Analysis
    coin_analysis(merged_data)
    
     # Step 7 - Buy Sell Analysis
    buy_sell_analysis(merged_data)
    
    # Step 8 - Trader Analysis
    trader_analysis(merged_data)
    
    # Step 9 - Correction Analysis
    correlation_analysis(merged_data)
    
    # Step 10 - Create Charts
    create_all_charts(merged_data)
    
    # Step 11 - Export Summary Tables
    export_summary_tables(merged_data)

    print("\n✅ Project completed successfully!")
    
def create_all_charts(merged_data):

    os.makedirs("output/charts", exist_ok=True)

    charts = [

        (
            merged_data.groupby("classification")["Closed PnL"].mean(),
            "Average Closed PnL by Sentiment",
            "average_pnl_by_sentiment.png"
        ),

        (
            merged_data.groupby("classification")["Closed PnL"].sum(),
            "Total Closed PnL by Sentiment",
            "total_pnl_by_sentiment.png"
        ),

        (
            merged_data["classification"].value_counts(),
            "Trade Count by Sentiment",
            "trade_count_by_sentiment.png"
        ),

        (
            merged_data["Side"].value_counts(),
            "BUY vs SELL Count",
            "buy_sell_count.png"
        ),

        (
            merged_data.groupby("Side")["Closed PnL"].sum(),
            "BUY vs SELL Profit",
            "buy_sell_profit.png"
        ),

        (
            merged_data.groupby("Coin")["Closed PnL"]
            .sum()
            .sort_values(ascending=False)
            .head(10),
            "Top 10 Coins by Profit",
            "top10_coins.png"
        ),

        (
            merged_data.groupby("Account")["Closed PnL"]
            .sum()
            .sort_values(ascending=False)
            .head(10),
            "Top 10 Traders",
            "top10_traders.png"
        )
    ]

    for data, title, filename in charts:

        plt.figure(figsize=(10, 5))

        data.plot(kind="bar")

        plt.title(title)

        plt.tight_layout()

        plt.savefig(f"output/charts/{filename}")

        plt.close()

        print(f"Saved: {filename}")

    plt.figure(figsize=(10,5))

    merged_data["Closed PnL"].hist(bins=50)

    plt.title("Closed PnL Distribution")

    plt.tight_layout()

    plt.savefig("output/charts/pnl_distribution.png")

    plt.close()

    print("Saved: pnl_distribution.png")

#-----------------------------

def export_summary_tables(merged_data):

    os.makedirs("output/tables", exist_ok=True)

    # ----------------------------
    # Sentiment Summary
    # ----------------------------
    sentiment_summary = (
        merged_data.groupby("classification")["Closed PnL"]
        .agg(
            Trades="count",
            Average_PnL="mean",
            Total_PnL="sum"
        )
    )

    sentiment_summary.to_csv(
        "output/tables/sentiment_summary.csv"
    )

    # ----------------------------
    # Coin Summary
    # ----------------------------
    coin_summary = (
        merged_data.groupby("Coin")["Closed PnL"]
        .agg(
            Trades="count",
            Average_PnL="mean",
            Total_PnL="sum"
        )
        .sort_values(by="Total_PnL", ascending=False)
    )

    coin_summary.to_csv(
        "output/tables/coin_summary.csv"
    )

    # ----------------------------
    # BUY SELL Summary
    # ----------------------------
    buy_sell_summary = (
        merged_data.groupby("Side")["Closed PnL"]
        .agg(
            Trades="count",
            Average_PnL="mean",
            Total_PnL="sum"
        )
    )

    buy_sell_summary.to_csv(
        "output/tables/buy_sell_summary.csv"
    )

    # ----------------------------
    # Trader Summary
    # ----------------------------
    trader_summary = (
        merged_data.groupby("Account")["Closed PnL"]
        .agg(
            Trades="count",
            Average_PnL="mean",
            Total_PnL="sum"
        )
        .sort_values(by="Total_PnL", ascending=False)
    )

    trader_summary.to_csv(
        "output/tables/trader_summary.csv"
    )

    print("✅ Summary tables exported successfully!")


if __name__ == "__main__":
    main()
    
