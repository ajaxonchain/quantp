"""Market Data Layer: load, generate, clean and inspect OHLCV data."""

import numpy as np
import pandas as pd

OHLCV_COLUMNS = ["Date", "Open", "High", "Low", "Close", "Volume"]


def generate_synthetic_ohlcv(n=500, start_price=100.0, seed=42, inject_missing=True):
    """Generate a reproducible synthetic OHLCV dataset using a GBM price path."""
    rng = np.random.default_rng(seed)
    dt = 1 / 252
    mu, sigma = 0.10, 0.20

    log_returns = rng.normal((mu - 0.5 * sigma ** 2) * dt, sigma * np.sqrt(dt), n)
    close = start_price * np.exp(np.cumsum(log_returns))

    open_ = np.empty(n)
    open_[0] = start_price
    open_[1:] = close[:-1]

    wick = np.abs(rng.normal(0, 0.01, n)) * close
    high = np.maximum(open_, close) + wick
    low = np.minimum(open_, close) - wick
    volume = rng.integers(100_000, 1_000_000, n).astype(float)

    dates = pd.bdate_range("2022-01-03", periods=n)
    df = pd.DataFrame(
        {
            "Date": dates,
            "Open": open_,
            "High": high,
            "Low": low,
            "Close": close,
            "Volume": volume,
        }
    )

    if inject_missing:
        # Seed a few dirty values so the cleaning step has something to fix.
        df.loc[df.sample(5, random_state=seed).index, "Close"] = np.nan
        df.loc[df.sample(3, random_state=seed + 1).index, "Volume"] = np.nan
        df.loc[df.sample(2, random_state=seed + 2).index, "Low"] = -1.0

    return df


def load_ohlcv(path):
    """Read a CSV file into an OHLCV DataFrame with a parsed Date column."""
    df = pd.read_csv(path, parse_dates=["Date"])
    return df


def clean_ohlcv(df):
    """Detect and handle missing/invalid values; return a sorted, clean copy."""
    df = df.copy()
    df = df.drop_duplicates(subset="Date").sort_values("Date").reset_index(drop=True)

    price_cols = ["Open", "High", "Low", "Close"]
    df[price_cols] = df[price_cols].where(df[price_cols] > 0)
    df[price_cols] = df[price_cols].ffill().bfill()

    df["Volume"] = df["Volume"].fillna(df["Volume"].median())

    df["High"] = df[["High", "Open", "Close"]].max(axis=1)
    df["Low"] = df[["Low", "Open", "Close"]].min(axis=1)
    return df


def inspect(df):
    """Return a dictionary summarising the dataset shape, types and statistics."""
    return {
        "shape": df.shape,
        "dtypes": df.dtypes,
        "head": df.head(),
        "missing": df.isna().sum(),
        "describe": df.describe(),
    }
