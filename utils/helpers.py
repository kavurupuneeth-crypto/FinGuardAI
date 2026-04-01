def format_currency(amount):
    """Formats a number as Indian Rupee string"""
    return f"Rs.{amount:,.2f}"

def format_percent(ratio):
    """Formats a decimal ratio as percentage string"""
    return f"{ratio:.1%}"

def format_months(months):
    """Formats emergency fund months into a readable string"""
    if months < 1:
        return "Less than 1 month"
    elif months < 6:
        return f"{months:.1f} months"
    else:
        return f"{months:.1f} months (Good)"

def get_risk_color(risk_level):
    """Returns emoji color based on risk level"""
    return {
        'HIGH': '🔴',
        'MEDIUM': '🟡',
        'LOW': '🟢'
    }.get(risk_level, '⚪')

def get_health_color(health_label):
    """Returns emoji based on financial health label"""
    return {
        'Excellent': '🌟',
        'Stable': '✅',
        'Critical': '🚨'
    }.get(health_label, '⚪')

def parse_stock_prices(raw_input):
    """Parses a comma-separated string of stock prices into a list of floats"""
    try:
        return [float(p.strip()) for p in raw_input.split(',') if p.strip()]
    except ValueError:
        return []
