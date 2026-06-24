"""Evaluation Layer: backtest the strategy and compute performance metrics."""

import numpy as np
import pandas as pd

from execution import quote


def backtest(df, spread_frac=0.0005):
    """Backtest a long/flat strategy using the bid/ask spread for fills.

    Enters long at the ask on a BUY signal and exits at the bid on a SELL
    signal. Returns (trades, equity, metrics).
    """
    df = df.copy()
    spread = df["Close"] * spread_frac

    trades = []
    entry = None
    for i, row in df.iterrows():
        bid, ask = quote(row["Close"], spread.loc[i])
        if row["Signal"] == 1 and entry is None:
            entry = {"entry_date": row["Date"], "entry_price": ask}
        elif row["Signal"] == -1 and entry is not None:
            trades.append(_close_trade(entry, row["Date"], bid))
            entry = None

    if entry is not None:
        last = df.iloc[-1]
        bid, _ = quote(last["Close"], spread.iloc[-1])
        trades.append(_close_trade(entry, last["Date"], bid))

    trades = pd.DataFrame(trades)

    cost = np.where(df["Signal"] != 0, spread_frac / 2, 0.0)
    strat_return = df["Position"].shift(1).fillna(0) * df["Return"] - cost
    equity = pd.DataFrame(
        {
            "Date": df["Date"],
            "StrategyCum": (1 + strat_return.fillna(0)).cumprod() - 1,
            "BuyHoldCum": (1 + df["Return"].fillna(0)).cumprod() - 1,
        }
    )

    metrics = _metrics(trades, equity)
    return trades, equity, metrics


def _close_trade(entry, exit_date, exit_price):
    pnl = exit_price - entry["entry_price"]
    return {
        **entry,
        "exit_date": exit_date,
        "exit_price": exit_price,
        "pnl": pnl,
        "return": exit_price / entry["entry_price"] - 1,
    }


def _metrics(trades, equity):
    n = len(trades)
    wins = int((trades["pnl"] > 0).sum()) if n else 0
    losses = int((trades["pnl"] <= 0).sum()) if n else 0
    return {
        "total_trades": n,
        "winning_trades": wins,
        "losing_trades": losses,
        "win_rate": wins / n if n else 0.0,
        "strategy_return": float(equity["StrategyCum"].iloc[-1]),
        "buy_hold_return": float(equity["BuyHoldCum"].iloc[-1]),
    }
