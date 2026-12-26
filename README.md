# 📈 FinanceForecaster: Algorithmic Market & Crypto Trend Engine

**SkillMe Data Science Internship · 4-Week Remote Project**

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![pandas](https://img.shields.io/badge/pandas-time--series-150458)
![Status](https://img.shields.io/badge/Progress-Week%202%20of%204-orange)

> ⚠️ **Not financial advice.** This project is for learning and educational purposes only. Nothing here is a recommendation to buy or sell any security or cryptocurrency. Past price behaviour does not predict future results.

## 📌 About
I pull real stock price data, explore trends, engineer trading features, build a simple forecasting model, and finish with an interactive dashboard. The goal is to learn time-series data handling and to stay honest about how hard it is to forecast markets.

**Intern:** Rohan Prajapati · **Domain:** Data Science · **Programme:** [SkillMe Internship](https://www.skill-me-intern.in)

## 🗓️ Progress

| Week | Task | Status | Notebook / App |
|---|---|---|---|
| 1 | Pull Stock Data and Explore Trends | ✅ Done | `week1_stock_trends.ipynb` |
| 2 | Clean Data and Engineer Trading Features | ✅ Done | `week2_features_signals.ipynb` |
| 3 | Forecast Prices with Linear Regression | ⏳ Upcoming | – |
| 4 | Streamlit Dashboard and Write-Up | ⏳ Upcoming | – |

## 🔍 What's inside

### Week 1 – Pull Stock Data and Explore Trends
- Downloaded 2 years of daily data for **AAPL, MSFT, TSLA** with `yfinance`
- Verified a proper `DatetimeIndex`
- Closing-price chart for all tickers, with legend
- Daily returns (`pct_change()`) and a return histogram
- 20-day and 50-day rolling averages plotted against price
- Volatility comparison using the standard deviation of daily returns
- Stretch: candlestick chart with `mplfinance`

### Week 2 – Clean Data and Engineer Trading Features
- Checked for missing trading days. Market holidays are left as gaps rather than filled with invented prices
- `add_features(df)` builds `return_1d`, `ma_20`, `ma_50` and `lag_1`
- Moving-average **crossover signal**: `1` (bullish) when `ma_20` crosses above `ma_50`, `-1` (bearish) when it crosses below, `0` otherwise, detected with `.shift(1)`
- NaN sanity checks, so no unexpected missing values beyond the rolling-window warm-up
- Price chart with signal markers (green ▲ bullish, red ▼ bearish)
- Saved feature files per ticker, reloaded to verify
- Stretch: 14-day RSI

**Signals found over the 2-year period:**

| Ticker | Bullish (+1) | Bearish (-1) |
|---|---|---|
| AAPL | 6 | 7 |
| MSFT | 4 | 4 |
| TSLA | 6 | 5 |

> Crossover signals are *lagging* indicators: they confirm a trend after it has already started. They are a learning tool, not a prediction.

## 🗂️ Repository structure
```
.
├── week1_stock_trends.ipynb        # Week 1: data download and exploration
├── week2_features_signals.ipynb    # Week 2: features + crossover signals (includes Week 1 section)
├── data/
│   ├── AAPL_features.csv
│   ├── MSFT_features.csv
│   └── TSLA_features.csv
├── requirements.txt
└── README.md
```
The `data/` CSVs are generated when you run the Week 2 notebook.

## 🚀 How to run

**Option 1: Google Colab (easiest)**
1. Upload a notebook to [Google Colab](https://colab.research.google.com)
2. Runtime → **Run all**

**Option 2: Locally**
```bash
git clone https://github.com/Rohan33833/<your-repo-name>.git
cd <your-repo-name>
pip install -r requirements.txt
jupyter notebook
```
An internet connection is required, because data is fetched live from Yahoo Finance. If `yfinance` returns empty data, check the ticker symbols and your connection.

## 🛠️ Tech stack
Python · pandas · NumPy · matplotlib · mplfinance · yfinance · scikit-learn *(Week 3)* · Streamlit *(Week 4)*

## ⚠️ Limitations
- Data comes from Yahoo Finance via `yfinance`, an unofficial API, so availability and adjustments may change
- Only 3 tickers and a 2-year window are used
- Moving-average crossovers are simple indicators and ignore transaction costs, news and market context
- Stock prices are genuinely hard to predict. Results from later weeks should be read with that in mind

## 🔗 Links
- LinkedIn posts: [Week 1](https://www.linkedin.com/feed/update/urn:li:activity:7539616227460018177/) · [Week 2](https://www.linkedin.com/feed/update/urn:li:activity:7542602969377218560/)
- GitHub: [@Rohan33833](https://github.com/Rohan33833)

## 📄 Disclaimer
This repository is an educational project completed as part of the SkillMe internship. It is **not financial advice**, and the author is not a licensed financial advisor.
