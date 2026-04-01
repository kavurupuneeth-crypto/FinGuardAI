def generate_insights(data, analysis, risk):
    """Generates human-readable financial insights using all available metrics"""
    insights = []

    emi_ratio = analysis['emi_ratio']
    savings = analysis['savings']
    savings_rate = analysis['savings_rate']
    expense_ratio = analysis['expense_ratio']
    emergency_fund_months = analysis['emergency_fund_months']
    suggested_sip = analysis['suggested_sip']
    stock_trend = analysis['stock_trend']
    stock_volatility = analysis['stock_volatility']
    risk_level = risk['risk_level']
    health_label = risk['health_label']

    # EMI insight
    if risk_level == 'HIGH':
        insights.append(f"Your EMI is critically high at {emi_ratio:.1%} of income. Immediate debt reduction is recommended.")
    elif risk_level == 'MEDIUM':
        insights.append(f"Your EMI ratio is {emi_ratio:.1%}, which is moderate. Keep it under 25% for financial stability.")
    else:
        insights.append(f"Your EMI ratio is healthy at {emi_ratio:.1%}. You are managing debt well.")

    # Savings insight
    if savings < 0:
        insights.append(f"You are overspending by Rs.{abs(savings):,.0f} per month. Cut expenses immediately.")
    elif savings_rate < 0.1:
        insights.append(f"Your savings rate is very low at {savings_rate:.1%}. Aim for at least 20% of income.")
    elif savings_rate >= 0.2:
        insights.append(f"Great savings rate of {savings_rate:.1%}! You are saving Rs.{savings:,.0f} per month.")
    else:
        insights.append(f"You are saving Rs.{savings:,.0f}/month ({savings_rate:.1%} of income). Try to push towards 20%.")

    # Expense insight
    if expense_ratio > 0.6:
        insights.append(f"Your expenses consume {expense_ratio:.1%} of income. Review and cut non-essential spending.")
    else:
        insights.append(f"Expense ratio is {expense_ratio:.1%} of income — within acceptable range.")

    # Emergency fund insight
    if emergency_fund_months < 1:
        insights.append("Critical: You have less than 1 month of emergency fund. Build this as your top priority.")
    elif emergency_fund_months < 3:
        insights.append(f"Emergency fund covers only {emergency_fund_months:.1f} months. Target at least 6 months of expenses.")
    elif emergency_fund_months >= 6:
        insights.append(f"Excellent! Your emergency fund covers {emergency_fund_months:.1f} months of expenses.")

    # SIP / investment insight
    if suggested_sip > 0:
        insights.append(f"Based on your savings, you can invest Rs.{suggested_sip:,.0f}/month in SIP for long-term wealth.")

    # Stock insight
    if stock_trend != 'N/A':
        insights.append(f"Your stock portfolio is {stock_trend} with {stock_volatility} volatility.")

    # Overall health
    insights.append(f"Overall financial health: {health_label} (Score: {risk['risk_score']}/100)")

    return insights
