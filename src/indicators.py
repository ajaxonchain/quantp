"""Analytics Layer: returns, moving averages, volatility and volume trends."""


def add_indicators(df, short_window=20, long_window=50, vol_window=20):
    """Add returns and trading indicators to an OHLCV DataFrame."""
    df = df.copy()

    df["Return"] = df["Close"].pct_change()
    df["CumReturn"] = (1 + df["Return"]).cumprod() - 1

    df["MA_Short"] = df["Close"].rolling(short_window).mean()
    df["MA_Long"] = df["Close"].rolling(long_window).mean()

    df["Volatility"] = df["Return"].rolling(vol_window).std()
    df["VolumeAvg"] = df["Volume"].rolling(vol_window).mean()

    return df
