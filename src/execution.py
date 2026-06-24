"""Execution Layer: bid/ask spread model and market/limit order simulation."""


def quote(close, spread):
    """Return (bid, ask) around the close price for a given absolute spread."""
    bid = close - spread / 2
    ask = close + spread / 2
    return bid, ask


def market_order(side, close, spread):
    """Execute a market order immediately at the ask (BUY) or bid (SELL)."""
    bid, ask = quote(close, spread)
    price = ask if side == "BUY" else bid
    return {"executed": True, "side": side, "price": price}


def limit_order(side, close, limit_price, spread):
    """Execute a limit order only if the quote crosses the limit price."""
    bid, ask = quote(close, spread)
    if side == "BUY":
        executed = ask <= limit_price
        price = ask if executed else None
    else:
        executed = bid >= limit_price
        price = bid if executed else None
    return {"executed": executed, "side": side, "price": price}
