import pandas as pd


def basic_analysis(merged_data):

    print("\n" + "=" * 60)
    print("MARKET SENTIMENT ANALYSIS")
    print("=" * 60)

    # Number of trades
    trades = (
        merged_data
        .groupby("classification")
        .size()
        .sort_values(ascending=False)
    )

    print("\nNumber of Trades:")
    print(trades)

    # Average PnL
    avg_pnl = (
        merged_data
        .groupby("classification")["Closed PnL"]
        .mean()
        .sort_values(ascending=False)
    )

    print("\nAverage Closed PnL:")
    print(avg_pnl)

    # Total PnL
    total_pnl = (
        merged_data
        .groupby("classification")["Closed PnL"]
        .sum()
        .sort_values(ascending=False)
    )

    print("\nTotal Closed PnL:")
    print(total_pnl)

    # Win Rate
    win_rate = (
        merged_data
        .assign(Win=merged_data["Closed PnL"] > 0)
        .groupby("classification")["Win"]
        .mean() * 100
    )

    print("\nWin Rate (%):")
    print(win_rate.round(2))