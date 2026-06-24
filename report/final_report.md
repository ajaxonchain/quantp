# Simplified Quant Trading System — Final Report

**Quantitative Modelling Program | Final Project**

---

## 1. Project Overview

This project implements a simplified quantitative trading workflow that mirrors how a
real research-to-execution pipeline is structured. It covers the full path from raw
market data to an evaluated trading strategy, organised into five layers:

| Layer | Responsibility |
| :---- | :---- |
| Market Data | Load, clean and inspect OHLCV data |
| Analytics | Compute returns and trading indicators |
| Signal Engine | Generate BUY/SELL signals |
| Execution | Simulate market and limit orders with a bid/ask spread |
| Evaluation | Backtest the strategy and measure performance |

The goal is not a production system but to build intuition for how quantitative trading
workflows operate end to end.

---

## 2. Dataset Description

We use a **reproducible synthetic OHLCV dataset** generated from a seeded
geometric-Brownian-motion (GBM) price path. Synthetic data was chosen so the results are
fully reproducible with no dependency on a live data source.

- **Records:** 500 trading days (business-day frequency, starting 2022-01-03)
- **Start price:** 100.0
- **Drift / volatility:** μ = 10% annual, σ = 20% annual
- **Fields:** Date, Open, High, Low, Close, Volume (the minimum required OHLCV schema)

To exercise the cleaning stage, a small number of missing `Close`/`Volume` values and a
couple of invalid (negative) `Low` values are injected into the raw file. The cleaning
step forward/back-fills missing prices, replaces missing volume with the median, removes
non-positive prices, and repairs High/Low so they bound Open and Close.

---

## 3. Indicators Used

| Indicator | Definition | Why it is used |
| :---- | :---- | :---- |
| Simple Returns | `Close.pct_change()` | Bar-to-bar percentage move |
| Cumulative Returns | running product of `(1 + return)` | Total growth over time |
| Moving Average (short = 20, long = 50) | rolling mean of Close | Trend smoothing / trend direction |
| Rolling Volatility (20) | rolling std of returns | Measures market fluctuation |
| Volume Average (20) | rolling mean of Volume | Trading-activity trend |

The short/long moving averages drive the strategy; volatility and the volume average are
used for context and visualization.

---

## 4. Trading Strategy Logic

**Strategy A — Moving Average Crossover** (trend following):

- **BUY** when the short MA crosses **above** the long MA.
- **SELL** when the short MA crosses back **below** the long MA.

The position is **long (1)** while the short MA is above the long MA and **flat (0)**
otherwise. A signal is recorded only on the bars where the position changes
(`+1` = BUY entry, `-1` = SELL exit). This is a classic trend-following rule: it
participates when an uptrend is confirmed and steps aside when the trend reverses.

---

## 5. Execution Logic

Orders are filled against a simple bid/ask spread around the close:

```
Bid = Close − spread/2
Ask = Close + spread/2
```

- **Market BUY** fills at the **Ask**; **Market SELL** fills at the **Bid**.
- **Limit BUY** fills only if `Ask ≤ limit price`; **Limit SELL** only if `Bid ≥ limit price`.

In the backtest a proportional spread of **5 bps** (`spread_frac = 0.0005`) is applied, so
every entry pays the ask and every exit receives the bid. This captures two real effects:
**transaction cost** (the spread) and **execution uncertainty** (a limit order may never fill).

---

## 6. Results & Performance

Backtest of the crossover strategy on the 500-day sample:

| Metric | Value |
| :---- | :---- |
| Total Trades | 7 |
| Winning Trades | 2 |
| Losing Trades | 5 |
| Win Rate | 28.6% |
| Strategy Return | −6.72% |
| Buy & Hold Return | +7.45% |

On this sample the strategy **underperforms** a passive buy & hold.

---

## 7. Charts & Visualizations

All charts are saved in [`../plots/`](../plots) and are also rendered inline in the notebook.

- `price.png` — Close price
- `volume.png` — Trading volume with rolling average
- `signals.png` — Close + short/long MAs with BUY/SELL markers
- `volatility.png` — Rolling volatility
- `equity.png` — Cumulative return: strategy vs buy & hold

---

## 8. Key Observations

- The strategy trades only a handful of times (7 round trips), entering on trend
  confirmation and exiting on reversal.
- It spends part of the period **flat**, so it does not capture the full upward drift of
  the series, and it pays the spread on every trade.
- The low win rate (2 of 7) combined with the negative net return is the expected outcome
  of a trend-following rule on noisy, mean-drifting data: whipsaws around the MA crossover
  generate small losing trades that outweigh the few winners.
- Buy & hold benefits directly from the positive GBM drift, which a long/flat trend rule
  can only partially capture.

---

## 9. Limitations

- Single synthetic asset; results do not generalise to real markets.
- Long/flat only — no short positions, stop-loss, or position sizing.
- Fixed proportional spread; no slippage, market impact, or partial fills.
- A single parameter set (20/50 MAs) with no optimisation or walk-forward validation.

---

## 10. Conclusion

The project delivers a complete, reproducible quant workflow: market data is loaded and
cleaned, indicators and signals are computed, orders are executed against a bid/ask model,
and the resulting strategy is evaluated against a passive benchmark. The headline result —
a trend-following crossover underperforming buy & hold on a steadily rising series — is a
realistic and instructive outcome that highlights the cost of being out of the market and
the impact of transaction costs. The modular structure makes it straightforward to extend
with additional strategies, risk controls, or real datasets.
