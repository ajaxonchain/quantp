# Simplified Quant Trading System

Quantitative Modelling Program — Final Project. A simplified, end-to-end quantitative
trading workflow: market data → indicators → signals → execution → evaluation.

## Project Structure

```
.
├── notebook/
│   └── project_notebook.ipynb   # Full walkthrough with outputs and charts
├── src/
│   ├── data.py                  # Market Data Layer: generate/load/clean/inspect OHLCV
│   ├── indicators.py            # Analytics Layer: returns, MAs, volatility, volume avg
│   ├── signals.py               # Signal Engine: MA-crossover BUY/SELL signals
│   ├── execution.py             # Execution Layer: bid/ask spread, market & limit orders
│   ├── evaluation.py            # Evaluation Layer: backtest + performance metrics
│   ├── plots.py                 # Chart helpers
│   └── main.py                  # Runs the full pipeline
├── data/
│   └── dataset.csv              # Generated synthetic OHLCV dataset
├── plots/                       # Saved charts (price, volume, signals, volatility, equity)
├── report/
│   └── final_report.md          # Final report
└── README.md
```

## Requirements

- Python 3
- NumPy, Pandas, Matplotlib

```
pip install numpy pandas matplotlib
```

## How to Run

**Pipeline (regenerates the dataset and all plots):**

```
cd src
python main.py
```

This writes `data/dataset.csv` and the charts in `plots/`, then prints the strategy
performance metrics.

**Notebook:**

```
jupyter notebook notebook/project_notebook.ipynb
```

Run all cells top to bottom. The notebook imports the modules from `src/` and renders
every chart inline.

## Modules at a Glance

| Module | Problem Statement | What it does |
| :---- | :---- | :---- |
| `data.py` | 1 — Market Data | Generate/load OHLCV, clean missing & invalid values, inspect |
| `indicators.py` | 2 — Indicators | Simple/cumulative returns, short/long MA, volatility, volume avg |
| `signals.py` | 2 — Signals | Moving-average-crossover BUY/SELL signals (long/flat) |
| `execution.py` | 3 — Execution | Bid/ask spread model, market and limit order fills |
| `evaluation.py` | 4 — Evaluation | Backtest, trade stats, strategy vs buy & hold |

## Strategy

**Moving Average Crossover** — long when the short MA (20) is above the long MA (50),
flat otherwise. Trades fill against a 5 bps bid/ask spread, so transaction cost is paid on
every entry and exit. See [`report/final_report.md`](report/final_report.md) for full
results and observations.

## Reproducibility

The dataset is generated from a seeded GBM price path, so `python main.py` reproduces the
same data, charts, and metrics on every run.
