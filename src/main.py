"""End-to-end pipeline: data -> indicators -> signals -> execution -> evaluation."""

import os

import matplotlib

matplotlib.use("Agg")

import data
import indicators
import signals
import execution
import evaluation
import plots

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(ROOT, "data")
PLOTS_DIR = os.path.join(ROOT, "plots")


def run():
    raw = data.generate_synthetic_ohlcv()
    csv_path = os.path.join(DATA_DIR, "dataset.csv")
    raw.to_csv(csv_path, index=False)

    df = data.clean_ohlcv(data.load_ohlcv(csv_path))
    df = indicators.add_indicators(df)
    df = signals.moving_average_crossover(df)

    last_close = df["Close"].iloc[-1]
    print("Sample market-order fill:", execution.market_order("BUY", last_close, spread=0.1))
    print("Sample limit-order (hit):", execution.limit_order("BUY", last_close, limit_price=last_close + 0.1, spread=0.1))
    print("Sample limit-order (miss):", execution.limit_order("BUY", last_close, limit_price=last_close - 0.1, spread=0.1))

    trades, equity, metrics = evaluation.backtest(df)

    figures = {
        "price.png": plots.plot_price(df),
        "volume.png": plots.plot_volume(df),
        "signals.png": plots.plot_signals(df),
        "volatility.png": plots.plot_volatility(df),
        "equity.png": plots.plot_equity(equity),
    }
    for name, fig in figures.items():
        fig.savefig(os.path.join(PLOTS_DIR, name), bbox_inches="tight", dpi=120)

    print("\n=== Strategy Performance ===")
    for key, value in metrics.items():
        print(f"{key:>16}: {value}")

    return df, trades, equity, metrics


if __name__ == "__main__":
    run()
