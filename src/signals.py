"""Signal Engine: generate BUY/SELL signals from indicators."""

import numpy as np


def moving_average_crossover(df):
    """Strategy A — go long when short MA > long MA, flat otherwise.

    Adds a `Position` column (1 = long, 0 = flat) and a `Signal` column
    marking the bars where the position changes (+1 = BUY, -1 = SELL).
    """
    df = df.copy()

    df["Position"] = np.where(df["MA_Short"] > df["MA_Long"], 1, 0)
    df.loc[df["MA_Long"].isna(), "Position"] = 0

    df["Signal"] = df["Position"].diff().fillna(0)
    return df
