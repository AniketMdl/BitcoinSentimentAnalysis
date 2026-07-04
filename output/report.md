# Bitcoin Market Sentiment vs Trader Performance Analysis

# 1. Objective

The objective of this project is to analyze the relationship between Bitcoin market sentiment and trader performance using historical trading data and the Fear & Greed Index.

---

# 2. Datasets Used

## Historical Trader Dataset

Contains more than 211,000 historical trades including:

- Account
- Coin
- Trade Size
- Execution Price
- BUY/SELL Side
- Closed Profit & Loss
- Fees

## Bitcoin Fear & Greed Dataset

Contains daily market sentiment classified as:

- Extreme Fear
- Fear
- Neutral
- Greed
- Extreme Greed

---

# 3. Methodology

The project follows these steps:

1. Load datasets.
2. Clean missing values.
3. Convert timestamps.
4. Merge datasets using the common date.
5. Perform Exploratory Data Analysis.
6. Generate charts.
7. Export summary tables.
8. Draw conclusions.

---

# 4. Analysis

## Market Sentiment

Analysis included:

- Number of trades
- Average Closed PnL
- Total Closed PnL
- Win Rate

### Findings

- Fear had the highest number of trades.
- Extreme Greed produced the highest average Closed PnL.
- Fear generated the highest cumulative profit.
- Extreme Greed achieved the highest win rate.

---

## Coin Analysis

Analysis included:

- Most traded coins
- Highest profit coins
- Average PnL by coin

### Findings

- HYPE was the most traded asset.
- @107 generated the highest cumulative profit.
- @109 recorded the highest average profit per trade.

---

## BUY vs SELL Analysis

Analysis included:

- Trade count
- Total profit
- Average profit
- Win rate

### Findings

- SELL trades slightly exceeded BUY trades.
- SELL trades generated higher cumulative profits.
- SELL trades had a significantly higher win rate.

---

## Trader Performance

Analysis included:

- Top profitable traders
- Losing traders
- Most active traders

### Findings

- A small number of traders generated a significant share of total profits.
- The most active trader executed over 40,000 trades.
- High trading activity alone did not guarantee higher profitability.

---

## Correlation Analysis

Correlation analysis was performed on:

- Execution Price
- Size Tokens
- Size USD
- Closed PnL
- Fee

This analysis helps identify relationships between trading variables and profitability.

---

# 5. Visualizations

The following charts were generated:

- Average PnL by Sentiment
- Total PnL by Sentiment
- Trade Count by Sentiment
- BUY vs SELL Count
- BUY vs SELL Profit
- Top 10 Coins by Profit
- Top 10 Traders
- Closed PnL Distribution

---

# 6. Conclusion

The analysis demonstrates that market sentiment influences trading behavior and profitability.

Key observations include:

- Fear periods attracted the highest trading activity.
- Extreme Greed resulted in the highest average profit per trade.
- SELL trades consistently outperformed BUY trades in both profitability and win rate.
- Trading frequency alone did not determine profitability.
- Combining market sentiment with historical trading performance can provide valuable insights for improving trading strategies.

---

# 7. Future Improvements

- Include leverage analysis.
- Apply machine learning models for profit prediction.
- Build an interactive dashboard using Streamlit or Power BI.
- Analyze performance at hourly and weekly intervals.