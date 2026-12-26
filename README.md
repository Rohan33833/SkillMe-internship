# 📈 FinanceForecaster: Algorithmic Market & Crypto Trend Engine

**SkillMe Data Science Internship · 4-Week Remote Project**

![Python](https://img.shields.io/badge/Python-3.10+-blue)
![pandas](https://img.shields.io/badge/pandas-time--series-150458)
![Streamlit](https://img.shields.io/badge/Dashboard-Streamlit-FF4B4B)
![Status](https://img.shields.io/badge/Progress-Week%204%20of%204-orange)

> ⚠️ **Not financial advice.** This project is for learning and educational purposes only. Nothing here is a recommendation to buy or sell any security or cryptocurrency. Past price behaviour does not predict future results.

## ⚡ Quick start (run the dashboard)
```bash
git clone https://github.com/Rohan33833/<your-repo-name>.git
cd <your-repo-name>
pip install -r requirements.txt
streamlit run app.py
```
Your browser opens at `http://localhost:8501`. An internet connection is needed, because prices are fetched live from Yahoo Finance.

## 📌 About
I pull real stock price data, explore trends, engineer trading features, build a simple forecasting model, and finish with an interactive dashboard. The goal is to learn time-series data handling and to stay honest about how hard it is to forecast markets.

**Intern:** Rohan Prajapati · **Domain:** Data Science · **Programme:** [SkillMe Internship](https://www.skill-me-intern.in)

## 🗓️ Progress

| Week | Task | Status | Notebook / App |
|---|---|---|---|
| 1 | Pull Stock Data and Explore Trends | ✅ Done | `week1_stock_trends.ipynb` |
| 2 | Clean Data and Engineer Trading Features | ✅ Done | `week2_features_signals.ipynb` |
| 3 | Forecast Prices with Linear Regression | ✅ Done | `week3_forecasting.ipynb` |
| 4 | Streamlit Dashboard and Write-Up | ✅ Done | `app.py` (run with `streamlit run app.py`) |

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

### Week 3 – Forecast Prices with Linear Regression
- Framed forecasting as supervised regression: target `next_close` = tomorrow's close (`shift(-1)`), final row dropped
- Features: `ma_20`, `ma_50`, `return_1d`, `lag_1`
- **Time-ordered 80/20 split** with no shuffling, plus an assertion that every test date comes after every training date (avoids look-ahead bias)
- Trained `LinearRegression` and evaluated with **MAE** and **RMSE** on the test set
- Compared against a **naive baseline** ("tomorrow's price = today's price")
- Actual vs predicted chart over the full test period
- Written evaluation generated from the computed metrics, so the conclusions always match the numbers
- Saved trained models and metrics to `models/` for the Week 4 dashboard
- Stretch: `RandomForestRegressor` compared with linear regression and the baseline

**Test-set results (RMSE, lower is better):**

| Ticker | Model RMSE | Naive RMSE | Model beats naive? |
|---|---|---|---|
| AAPL | ADD | ADD | ADD |
| MSFT | ADD | ADD | ADD |
| TSLA | ADD | ADD | ADD |

> Stock prices are genuinely hard to predict. Tomorrow's price is usually very close to today's, so the naive baseline is difficult to beat, and a model that only barely beats or loses to it is an expected, informative result rather than a failure.

### Week 4 – Streamlit Dashboard and Write-Up
An interactive dashboard (`app.py`) that packages the Week 1-3 work:
- **Ticker selector** (`st.selectbox`) for AAPL, MSFT and TSLA, plus a **date-range slider** to zoom into a period
- **Live data with caching**: `@st.cache_data(ttl=3600)` around the `yfinance` download, so widget clicks don't refetch
- **Price chart** with 20/50-day moving averages and crossover markers (green ▲ bullish, red ▼ bearish)
- **Signal summary** with `st.metric`: bullish count, bearish count and the most recent signal
- **Forecast section**: next-day close from the linear regression model shown next to the **naive baseline**, with the model's test-set **MAE/RMSE**
- A plain-language note on whether the model beat the baseline
- A prominent **"not financial advice"** disclaimer on the main page
- Stretch: a simple **$1,000 backtest** of the crossover strategy vs buy-and-hold (ignores costs and taxes)

**How the forecast section gets its model:** if `models/<ticker>_linreg.joblib` and `models/metrics.json` exist (created by the Week 3 notebook), the app loads them. Otherwise it trains a linear regression on the first 80% of the downloaded data and scores it on the last 20%, so the dashboard always works.

**Demo:** ADD_DEMO_LINK

## 🗂️ Repository structure
```
.
├── week1_stock_trends.ipynb        # Week 1: data download and exploration
├── week2_features_signals.ipynb    # Week 2: features + crossover signals (includes Week 1 section)
├── week3_forecasting.ipynb         # Week 3: linear regression forecast (includes Weeks 1-2)
├── app.py                          # Week 4: Streamlit dashboard
├── features.py                     # Shared feature engineering (add_features, build_model_frame)
├── data/
│   ├── AAPL_features.csv
│   ├── MSFT_features.csv
│   └── TSLA_features.csv
├── models/
│   ├── AAPL_linreg.joblib
│   ├── MSFT_linreg.joblib
│   ├── TSLA_linreg.joblib
│   └── metrics.json
├── requirements.txt
└── README.md
```
The `data/` CSVs are generated by the Week 2 section and the `models/` files by the Week 3 section when you run the notebook.

## 🚀 How to run

**Notebooks – Option 1: Google Colab (easiest)**
1. Upload a notebook to [Google Colab](https://colab.research.google.com)
2. Runtime → **Run all**

**Notebooks – Option 2: Locally**
```bash
git clone https://github.com/Rohan33833/<your-repo-name>.git
cd <your-repo-name>
pip install -r requirements.txt
jupyter notebook
```
An internet connection is required, because data is fetched live from Yahoo Finance. If `yfinance` returns empty data, check the ticker symbols and your connection.

## 🛠️ Tech stack
Python · pandas · NumPy · matplotlib · mplfinance · yfinance · scikit-learn · joblib · Streamlit

## ⚠️ Limitations
- Data comes from Yahoo Finance via `yfinance`, an unofficial API, so availability and adjustments may change
- Only 3 tickers and a 2-year window are used
- Moving-average crossovers are simple indicators and ignore transaction costs, news and market context
- Stock prices are genuinely hard to predict. The Week 3 model uses only past prices, so it should be read as a learning exercise, not a forecasting tool
- A single time-ordered train/test split is used; no walk-forward validation or hyperparameter tuning
- The dashboard shows a one-day-ahead point forecast only, with no confidence interval
- The optional backtest is a simplified long-only strategy: no trading costs, taxes or slippage, and only ~2 years of history
- Live data can occasionally be unavailable or rate-limited; the app shows an error message when that happens

## 🔗 Links
-LinkedIn posts: [Week 1](https://www.linkedin.com/feed/update/urn:li:activity:7539616227460018177/) · [Week 2](https://www.linkedin.com/feed/update/urn:li:activity:7542602969377218560/) · [Week 3](https://www.linkedin.com/feed/update/urn:li:activity:7542609808995008512/) · [Week 4](https://www.linkedin.com/feed/update/urn:li:activity:7542626678955544576/)
- GitHub: [@Rohan33833](https://github.com/Rohan33833)

## 📄 Disclaimer
This repository is an educational project completed as part of the SkillMe internship. It is **not financial advice**, and the author is not a licensed financial advisor.
