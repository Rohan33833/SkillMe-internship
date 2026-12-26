"""Shared feature engineering used by the notebooks and the Streamlit app."""
import pandas as pd

FEATURE_COLS = ["ma_20", "ma_50", "return_1d", "lag_1"]


def add_features(df: pd.DataFrame) -> pd.DataFrame:
    """Add return, moving-average, lag and crossover-signal columns to a single-ticker OHLCV DataFrame."""
    out = df.copy()

    out["return_1d"] = out["Close"].pct_change()
    out["ma_20"] = out["Close"].rolling(window=20).mean()
    out["ma_50"] = out["Close"].rolling(window=50).mean()
    out["lag_1"] = out["Close"].shift(1)

    prev_20 = out["ma_20"].shift(1)
    prev_50 = out["ma_50"].shift(1)

    bullish = (out["ma_20"] > out["ma_50"]) & (prev_20 <= prev_50)   # crossed above today
    bearish = (out["ma_20"] < out["ma_50"]) & (prev_20 >= prev_50)   # crossed below today

    out["signal"] = 0
    out.loc[bullish, "signal"] = 1
    out.loc[bearish, "signal"] = -1
    return out


def build_model_frame(f: pd.DataFrame) -> pd.DataFrame:
    """Add the next-day target and drop rows without features or target."""
    d = f.copy()
    d["next_close"] = d["Close"].shift(-1)
    return d.dropna(subset=FEATURE_COLS + ["next_close"])
