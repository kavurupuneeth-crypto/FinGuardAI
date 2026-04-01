import yfinance as yf


def fetch_and_check_trend(ticker: str) -> dict:
    # 1d with 1m interval = real-time intraday data
    data = yf.Ticker(ticker).history(period="1d", interval="1m")["Close"]

    if len(data) < 2:
        return {"ticker": ticker, "trend": "Unknown", "message": "Not enough real-time data."}

    open_price = round(data.iloc[0], 2)
    live_price = round(data.iloc[-1], 2)
    change_pct = round(((live_price - open_price) / open_price) * 100, 2)

    if live_price > open_price:
        trend, message = "Increasing", f"Good — {ticker} | Open: ₹{open_price} → Live: ₹{live_price} (+{change_pct}%)"
    elif live_price < open_price:
        trend, message = "Decreasing", f"Risk — {ticker} | Open: ₹{open_price} → Live: ₹{live_price} ({change_pct}%)"
    else:
        trend, message = "Stable", f"{ticker} | Stable at ₹{live_price} (0.0%)"

    return {"ticker": ticker, "open": open_price, "live": live_price, "change_pct": change_pct, "trend": trend, "message": message}
