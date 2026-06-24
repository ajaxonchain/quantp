"""Visualization helpers. Each function returns a Matplotlib figure."""

import matplotlib.pyplot as plt


def plot_price(df):
    fig, ax = plt.subplots(figsize=(12, 5))
    ax.plot(df["Date"], df["Close"], label="Close", color="black", lw=1)
    ax.set(title="Close Price", xlabel="Date", ylabel="Price")
    ax.legend()
    return fig


def plot_volume(df):
    fig, ax = plt.subplots(figsize=(12, 4))
    ax.bar(df["Date"], df["Volume"], color="steelblue", width=1.0)
    ax.plot(df["Date"], df["VolumeAvg"], color="orange", label="Volume Avg")
    ax.set(title="Trading Volume", xlabel="Date", ylabel="Volume")
    ax.legend()
    return fig


def plot_signals(df):
    fig, ax = plt.subplots(figsize=(12, 5))
    ax.plot(df["Date"], df["Close"], color="black", lw=1, label="Close")
    ax.plot(df["Date"], df["MA_Short"], color="blue", lw=1, label="MA Short")
    ax.plot(df["Date"], df["MA_Long"], color="red", lw=1, label="MA Long")

    buys = df[df["Signal"] == 1]
    sells = df[df["Signal"] == -1]
    ax.scatter(buys["Date"], buys["Close"], marker="^", color="green", s=90, label="BUY")
    ax.scatter(sells["Date"], sells["Close"], marker="v", color="red", s=90, label="SELL")

    ax.set(title="MA Crossover Signals", xlabel="Date", ylabel="Price")
    ax.legend()
    return fig


def plot_volatility(df):
    fig, ax = plt.subplots(figsize=(12, 4))
    ax.plot(df["Date"], df["Volatility"], color="purple")
    ax.set(title="Rolling Volatility", xlabel="Date", ylabel="Std of returns")
    return fig


def plot_equity(equity):
    fig, ax = plt.subplots(figsize=(12, 5))
    ax.plot(equity["Date"], equity["StrategyCum"], label="Strategy", color="green")
    ax.plot(equity["Date"], equity["BuyHoldCum"], label="Buy & Hold", color="gray")
    ax.set(title="Cumulative Return: Strategy vs Buy & Hold", xlabel="Date", ylabel="Return")
    ax.legend()
    return fig
