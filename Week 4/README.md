# 📈 FinanceForecaster Dashboard (Week 4)

**Streamlit dashboard for stock trend analysis and next-day forecasting**
SkillMe Data Science Internship · *FinanceForecaster: Algorithmic Market & Crypto Trend Engine*

> ⚠️ **Not financial advice. For educational purposes only.**
> This project is a learning exercise. Nothing it shows is a recommendation to buy or sell any security, and past price behaviour does not predict future results. Do not make trading decisions based on this dashboard.

**Demo video:** (https://www.linkedin.com/feed/update/urn:li:activity:7542626678955544576/)

---

## 1. What this project does
The dashboard lets you pick a stock (AAPL, MSFT or TSLA) and see:

- **Price trend:** closing price with 20-day and 50-day moving averages
- **Crossover signals:** green ▲ when the 20-day average crosses above the 50-day (bullish), red ▼ when it crosses below (bearish), with counts and the most recent signal
- **Next-day forecast:** a linear regression prediction shown next to a **naive baseline** ("tomorrow's price = today's price"), with the model's test-set **MAE** and **RMSE**
- **Date range slider** to zoom into a specific period
- **Stretch:** a simple $1,000 backtest of the crossover strategy versus buy-and-hold

## 2. Screenshots


```

```

## 3. How to set up and run

**Requirements:** Python 3.10 or newer, and an internet connection (prices are fetched live from Yahoo Finance).

```bash
# 1. Get the code
git clone https://github.com/Rohan33833/<your-repo-name>.git
cd <your-repo-name>

# 2. (Optional but recommended) create a virtual environment
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Start the dashboard
streamlit run app.py
```

Your browser opens at **http://localhost:8501**. Use the sidebar to choose a ticker and date range.

**Troubleshooting**
- *"No data returned for ..."*: check your internet connection and try again. Yahoo Finance is occasionally unavailable or rate-limited.
- *`ModuleNotFoundError`*: run `pip install -r requirements.txt` again inside the same environment you start Streamlit from.
- *Port already in use*: run `streamlit run app.py --server.port 8502`.

## 4. Project structure
```
.
├── app.py                          # Streamlit dashboard
├── features.py                     # Feature engineering shared with the notebooks
├── models/
│   ├── AAPL_linreg.joblib          # Trained models from the Week 3 notebook
│   ├── MSFT_linreg.joblib
│   ├── TSLA_linreg.joblib
│   └── metrics.json                # Test-set MAE/RMSE for model and baseline
├── week1_stock_trends.ipynb        # Week 1: data download and exploration
├── week2_features_signals.ipynb    # Week 2: features and crossover signals
├── week3_forecasting.ipynb         # Week 3: linear regression forecast
├── requirements.txt
└── README.md
```
If the `models/` folder is missing, the app trains a linear regression on the first 80% of the downloaded data and scores it on the last 20%, so the dashboard still works. The page tells you which of the two it used.

## 5. Forecasting approach

**Data:** 2 years of daily prices from Yahoo Finance via `yfinance`, cached for one hour (`@st.cache_data(ttl=3600)`) so changing a widget does not refetch.

**Features** (built in `features.py`), all computed from past prices only:

| Feature | Meaning |
|---|---|
| `ma_20`, `ma_50` | 20-day and 50-day moving averages of the close |
| `return_1d` | 1-day percentage return |
| `lag_1` | previous day's closing price |

**Target:** `next_close`, the next trading day's closing price (the close shifted back by one day).

**Model:** scikit-learn `LinearRegression`.

**Validation:** a **time-ordered** 80/20 split. The first 80% of rows (by date) are used for training and the last 20% for testing, with **no shuffling**, so the model never sees the future.

**Evaluation:** MAE and RMSE on the test set, compared with a naive baseline that predicts "tomorrow = today". A model is only useful if it beats this baseline.

**Crossover signal:** `1` on the day the 20-day average crosses above the 50-day, `-1` on the day it crosses below, `0` otherwise, detected by comparing today's relationship with yesterday's using `.shift(1)`.

## 6. Known limitations
- **Stock prices are genuinely hard to predict.** Tomorrow's price is usually very close to today's, so the naive baseline is difficult to beat. A model that barely beats it, or loses to it, is a normal result.
- The model uses only past prices. It ignores news, earnings, macroeconomic conditions and market sentiment.
- Only 3 tickers and about 2 years of history are used.
- One time-ordered train/test split, with no walk-forward validation or hyperparameter tuning.
- The forecast is a single one-day-ahead point estimate with no confidence interval.
- Moving-average crossovers are *lagging* indicators: they confirm a trend after it has started.
- The backtest is simplified (long-only, starts in cash, ignores trading costs, taxes and slippage).
- Data comes from `yfinance`, an unofficial interface to Yahoo Finance, so availability and adjusted prices may change.

## 7. Tech stack
Python · Streamlit · pandas · NumPy · matplotlib · scikit-learn · joblib · yfinance

## 8. Author
**Rohan Prajapati** · [GitHub @Rohan33833](https://github.com/Rohan33833)

## 9. Disclaimer
This repository is an educational project completed as part of the SkillMe internship. It is **not financial advice**, and the author is not a licensed financial advisor.
