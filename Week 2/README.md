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

---

# Week 2 – Clean Data and Engineer Trading Features

> ⚠️ **Not financial advice.** Moving-average crossover signals here are simple educational indicators, not trading recommendations.

## What Week 2 adds
- Missing-day check (market holidays are left as gaps; only genuine `NaN` prices are forward-filled)
- `add_features(df)` producing `return_1d`, `ma_20`, `ma_50`, `lag_1`
- Moving-average crossover `signal` column (`1` bullish, `-1` bearish, `0` none)
- Bullish/bearish signal counts per ticker
- Price chart with signal markers
- Saved feature files: `data/<ticker>_features.csv`
- Stretch: 14-day RSI

## How to run
Open `week2_features_signals.ipynb` in Colab (it includes the Week 1 section) → Runtime → Run all.
The `data/` folder with the feature CSVs is created automatically.

## Files
- `week2_features_signals.ipynb` – Week 1 + Week 2 notebook
- `data/AAPL_features.csv`, `data/MSFT_features.csv`, `data/TSLA_features.csv` – generated when the notebook runs
