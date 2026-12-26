# FinanceForecaster – Week 1: Pull Stock Data and Explore Trends

> ⚠️ **Not financial advice.** This project is for learning and educational purposes only. Nothing here is a recommendation to buy or sell any security. Past performance does not predict future results.

## What this does
- Downloads 2 years of daily price data for **AAPL, MSFT, TSLA** using `yfinance`
- Plots closing prices and 20/50-day rolling averages
- Calculates daily returns (histogram for TSLA)
- Compares volatility (std of daily returns) across tickers
- Stretch: candlestick chart with `mplfinance`

## How to run
**Google Colab:** upload `week1_stock_trends.ipynb` → Runtime → Run all.

**Locally:**
```bash
pip install yfinance mplfinance pandas numpy matplotlib jupyter
jupyter notebook week1_stock_trends.ipynb
```
An internet connection is required (data is fetched live from Yahoo Finance). If `yfinance` returns empty data, check the ticker symbols and your connection.

## Files
- `week1_stock_trends.ipynb` – the analysis notebook
- `README.md` – this file

## Part of
SkillMe Data Science Internship – *FinanceForecaster: Algorithmic Market & Crypto Trend Engine* (Week 1 of 4).
