"""FinanceForecaster - Streamlit dashboard (SkillMe Data Science Internship, Week 4).

NOT FINANCIAL ADVICE. For learning and educational purposes only.
"""
import json
import os

import joblib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import streamlit as st
import yfinance as yf
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error

from features import FEATURE_COLS, add_features, build_model_frame

TICKERS = ["AAPL", "MSFT", "TSLA"]
MODELS_DIR = "models"

st.set_page_config(page_title="FinanceForecaster", page_icon="📈", layout="wide")

# ---------------------------------------------------------------- header
st.title("📈 FinanceForecaster")
st.caption("Algorithmic Market & Crypto Trend Engine · SkillMe Data Science Internship")
st.warning(
    "**Not financial advice – for educational purposes only.** "
    "This dashboard is a learning project. Nothing shown here is a recommendation to buy or sell any security, "
    "and past price behaviour does not predict future results."
)
st.write(
    "Pick a stock in the sidebar to see its price trend, moving-average crossover signals, and a next-day "
    "price forecast from a simple linear regression model, shown next to a naive baseline for comparison."
)


# ---------------------------------------------------------------- data
@st.cache_data(ttl=3600, show_spinner="Fetching price data...")
def load_prices(ticker: str, period: str = "2y") -> pd.DataFrame:
    """Download daily OHLCV data (cached for 1 hour so widget clicks don't refetch)."""
    df = yf.download(ticker, period=period, auto_adjust=True, progress=False)
    if df is None or df.empty:
        return pd.DataFrame()
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
    return df[["Open", "High", "Low", "Close", "Volume"]]


def _rmse(y_true, y_pred) -> float:
    return float(np.sqrt(mean_squared_error(y_true, y_pred)))


@st.cache_data(ttl=3600, show_spinner="Training model...")
def train_and_evaluate(feat: pd.DataFrame):
    """Fallback: train on the first 80% (by date) and score on the last 20%."""
    d = build_model_frame(feat)
    cut = int(len(d) * 0.8)
    X, y = d[FEATURE_COLS], d["next_close"]
    model = LinearRegression().fit(X.iloc[:cut], y.iloc[:cut])
    pred = model.predict(X.iloc[cut:])
    naive = d["Close"].iloc[cut:]
    metrics = {
        "Model MAE": float(mean_absolute_error(y.iloc[cut:], pred)),
        "Model RMSE": _rmse(y.iloc[cut:], pred),
        "Naive MAE": float(mean_absolute_error(y.iloc[cut:], naive)),
        "Naive RMSE": _rmse(y.iloc[cut:], naive),
    }
    return model, metrics


def get_model_and_metrics(ticker: str, feat: pd.DataFrame):
    """Use the saved model + metrics from models/ if present, otherwise train on the fly."""
    model_path = os.path.join(MODELS_DIR, f"{ticker}_linreg.joblib")
    metrics_path = os.path.join(MODELS_DIR, "metrics.json")
    if os.path.exists(model_path) and os.path.exists(metrics_path):
        try:
            model = joblib.load(model_path)
            with open(metrics_path) as fh:
                metrics = json.load(fh)[ticker]
            return model, metrics, "saved model from the Week 3 notebook (models/ folder)"
        except Exception:
            pass  # fall through to training
    model, metrics = train_and_evaluate(feat)
    return model, metrics, "model trained just now on the first 80% of the data"


def backtest(feat: pd.DataFrame, start_cash: float = 1000.0) -> pd.DataFrame:
    """Long-only crossover strategy vs buy-and-hold (ignores costs and taxes)."""
    d = feat.dropna(subset=["ma_50"]).copy()
    pos = d["signal"].replace(0, np.nan).map({1: 1, -1: 0}).ffill().fillna(0)   # in market after bullish, out after bearish
    ret = d["return_1d"].fillna(0)
    d["Crossover strategy"] = start_cash * (1 + pos.shift(1).fillna(0) * ret).cumprod()
    d["Buy & hold"] = start_cash * (1 + ret).cumprod()
    return d[["Crossover strategy", "Buy & hold"]]


# ---------------------------------------------------------------- sidebar
st.sidebar.header("Controls")
ticker = st.sidebar.selectbox("Choose a ticker", TICKERS)

prices = load_prices(ticker)
if prices.empty:
    st.error(
        f"No data returned for {ticker}. Check your internet connection and try again "
        "(Yahoo Finance may be temporarily unavailable)."
    )
    st.stop()

feat = add_features(prices)          # features computed on the full history so the moving averages are valid

min_d, max_d = feat.index.min().date(), feat.index.max().date()
start_d, end_d = st.sidebar.slider(
    "Date range", min_value=min_d, max_value=max_d, value=(min_d, max_d), format="YYYY-MM-DD"
)
show_ma = st.sidebar.checkbox("Show moving averages (20 / 50-day)", value=True)
show_signals = st.sidebar.checkbox("Show crossover markers", value=True)

view = feat.loc[str(start_d):str(end_d)]
if view.empty:
    st.warning("No trading days in the selected date range.")
    st.stop()

st.sidebar.caption(f"Data last updated through {max_d}. Cached for 1 hour.")

# ---------------------------------------------------------------- price + signals
st.subheader(f"{ticker}: price trend and crossover signals")

bull = view[view["signal"] == 1]
bear = view[view["signal"] == -1]
signals_in_view = view[view["signal"] != 0]
if signals_in_view.empty:
    latest_signal, latest_date = "None", "no crossover in this range"
else:
    last = signals_in_view.iloc[-1]
    latest_signal = "Bullish" if last["signal"] == 1 else "Bearish"
    latest_date = signals_in_view.index[-1].strftime("%Y-%m-%d")

c1, c2, c3, c4 = st.columns(4)
c1.metric("Latest close", f"${view['Close'].iloc[-1]:,.2f}")
c2.metric("Bullish crossovers", len(bull))
c3.metric("Bearish crossovers", len(bear))
c4.metric("Most recent signal", latest_signal, latest_date, delta_color="off")

fig, ax = plt.subplots(figsize=(12, 5))
ax.plot(view.index, view["Close"], label="Close", alpha=0.7)
if show_ma:
    ax.plot(view.index, view["ma_20"], label="20-day MA", linewidth=1.5)
    ax.plot(view.index, view["ma_50"], label="50-day MA", linewidth=1.5)
if show_signals:
    ax.scatter(bull.index, bull["Close"], marker="^", color="green", s=110, zorder=5, label="Bullish crossover")
    ax.scatter(bear.index, bear["Close"], marker="v", color="red", s=110, zorder=5, label="Bearish crossover")
ax.set_ylabel("Price (USD)")
ax.set_title(f"{ticker} closing price")
ax.grid(alpha=0.3)
ax.legend(loc="upper left")
st.pyplot(fig)
plt.close(fig)

# ---------------------------------------------------------------- forecast
st.subheader(f"{ticker}: next-day forecast vs naive baseline")

model, metrics, source = get_model_and_metrics(ticker, feat)
ready = feat.dropna(subset=FEATURE_COLS)
latest_row = ready.iloc[[-1]]
today_close = float(latest_row["Close"].iloc[0])
model_pred = float(model.predict(latest_row[FEATURE_COLS])[0])
naive_pred = today_close                       # naive baseline: tomorrow = today

f1, f2, f3 = st.columns(3)
f1.metric("Linear regression forecast", f"${model_pred:,.2f}", f"{model_pred - today_close:+.2f} vs today")
f2.metric("Naive baseline (tomorrow = today)", f"${naive_pred:,.2f}")
f3.metric("Forecast is for the day after", latest_row.index[0].strftime("%Y-%m-%d"))

st.markdown("**Test-set error (lower is better)**")
err = pd.DataFrame(
    {
        "MAE": [metrics["Model MAE"], metrics["Naive MAE"]],
        "RMSE": [metrics["Model RMSE"], metrics["Naive RMSE"]],
    },
    index=["Linear regression", "Naive baseline"],
)
st.dataframe(err.style.format("{:.2f}"))
st.caption(f"Source: {source}.")

if metrics["Model RMSE"] < metrics["Naive RMSE"]:
    st.info("On the test set, the model had a lower RMSE than the naive baseline, but short-term price "
            "prediction is hard and the margin may be small and unstable.")
else:
    st.info("On the test set, the model did **not** beat the naive baseline. That is a common and informative "
            "result: tomorrow's price is usually very close to today's, so the baseline is hard to beat.")

# ---------------------------------------------------------------- stretch: backtest
with st.expander("Stretch: what would $1,000 be worth? (crossover strategy vs buy & hold)"):
    bt = backtest(feat)
    st.line_chart(bt)
    b1, b2 = st.columns(2)
    b1.metric("Crossover strategy", f"${bt['Crossover strategy'].iloc[-1]:,.0f}")
    b2.metric("Buy & hold", f"${bt['Buy & hold'].iloc[-1]:,.0f}")
    st.caption(
        "Simplified long-only backtest: buy on a bullish crossover, move to cash on a bearish one, starting "
        "in cash. Ignores trading costs, taxes and slippage, and uses only ~2 years of data. "
        "Historical results are not predictive. Not financial advice."
    )

st.divider()
st.caption("Built with Streamlit, pandas, scikit-learn and yfinance · Educational project · Not financial advice.")
