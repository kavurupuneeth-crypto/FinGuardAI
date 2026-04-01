import logging

logger = logging.getLogger(__name__)

MAX_INCOME = 10_000_000  # 1 crore cap

def process_input(income, emi, expenses, stock_prices=None):
    """Validates, sanitizes and structures user input"""
    income = float(income)
    emi = float(emi)
    expenses = float(expenses)

    # Sanitize unrealistic values
    income = min(income, MAX_INCOME)
    emi = min(emi, MAX_INCOME)
    expenses = min(expenses, MAX_INCOME)

    # Validation warnings (non-blocking)
    if emi > income:
        logger.warning("EMI exceeds income — financially critical input")
    if expenses > income:
        logger.warning("Expenses exceed income — financially critical input")
    if emi + expenses > income:
        logger.warning("Total outflow exceeds income")

    return {
        'income': income,
        'emi': emi,
        'expenses': expenses,
        'stock_prices': [float(p) for p in stock_prices] if stock_prices else []
    }
