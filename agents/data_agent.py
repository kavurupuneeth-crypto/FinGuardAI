def collect_user_input():
    print("\n--- Financial Data Input ---")
    income   = float(input("Monthly Income (₹): "))
    emi      = float(input("Total EMI (₹): "))
    expenses = float(input("Monthly Expenses (₹): "))
    raw      = input("Stock tickers (comma-separated, e.g. RELIANCE.NS,TCS.NS): ")
    tickers  = [t.strip() for t in raw.split(",")] if raw.strip() else []
    return {
        "income": income,
        "emi": emi,
        "expenses": expenses,
        "tickers": tickers
    }


def process_input(income, emi, expenses, stock_prices=None):
    return {
        "income": float(income),
        "emi": float(emi),
        "expenses": float(expenses),
        "stock_prices": [float(p) for p in stock_prices] if stock_prices else []
    }
