def analyze_finances(data):
    """Calculates financial metrics and stock trends"""
    income = data['income']
    emi = data['emi']
    expenses = data['expenses']
    stock_prices = data['stock_prices']

    emi_ratio = round(emi / income, 4) if income > 0 else 0
    savings = round(income - emi - expenses, 2)
    disposable_income = round(income - (emi + expenses), 2)
    savings_rate = round(savings / income, 4) if income > 0 else 0
    expense_ratio = round(expenses / income, 4) if income > 0 else 0
    emergency_fund_months = round(savings / expenses, 2) if expenses > 0 else 0

    # Suggested SIP investment (30% of savings if positive)
    suggested_sip = round(max(savings * 0.3, 0), 2)

    # Stock trend + volatility
    stock_trend = 'N/A'
    stock_volatility = 'N/A'
    if len(stock_prices) >= 2:
        if stock_prices[-1] > stock_prices[0]:
            stock_trend = 'increasing'
        elif stock_prices[-1] < stock_prices[0]:
            stock_trend = 'decreasing'
        else:
            stock_trend = 'stable'

        price_range = max(stock_prices) - min(stock_prices)
        avg_price = sum(stock_prices) / len(stock_prices)
        volatility_pct = (price_range / avg_price) if avg_price > 0 else 0
        if volatility_pct > 0.2:
            stock_volatility = 'high'
        elif volatility_pct > 0.1:
            stock_volatility = 'moderate'
        else:
            stock_volatility = 'low'

    return {
        'emi_ratio': emi_ratio,
        'savings': savings,
        'stock_trend': stock_trend,
        'stock_volatility': stock_volatility,
        'disposable_income': disposable_income,
        'savings_rate': savings_rate,
        'expense_ratio': expense_ratio,
        'emergency_fund_months': emergency_fund_months,
        'suggested_sip': suggested_sip
    }
