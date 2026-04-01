def generate_report(data, analysis, risk, insights):
    """Combines all outputs into a structured report"""
    return {
        'financial_summary': {
            'income': data['income'],
            'emi': data['emi'],
            'expenses': data['expenses'],
            'savings': analysis['savings'],
            'disposable_income': analysis['disposable_income'],
            'savings_rate': f"{analysis['savings_rate']:.1%}",
            'expense_ratio': f"{analysis['expense_ratio']:.1%}",
            'emi_ratio': f"{analysis['emi_ratio']:.1%}",
            'emergency_fund_months': analysis['emergency_fund_months'],
            'suggested_sip': analysis['suggested_sip'],
            'stock_trend': analysis['stock_trend'],
            'stock_volatility': analysis['stock_volatility']
        },
        'risk_assessment': {
            'risk_level': risk['risk_level'],
            'risk_score': risk['risk_score'],
            'health_label': risk['health_label'],
            'flags': risk['flags'],
            'reasons': risk['reasons']
        },
        'insights': insights,
        'suggestions': _generate_suggestions(risk, analysis, data)
    }

def _generate_suggestions(risk, analysis, data):
    """Generate prioritized actionable suggestions based on risk and analysis"""
    suggestions = []

    # Critical fixes first
    if analysis['savings'] < 0:
        suggestions.append("URGENT: Reduce expenses or increase income — you are spending more than you earn")

    if risk['risk_level'] == 'HIGH':
        suggestions.append("Prioritize paying off high-interest debt immediately")
        suggestions.append("Consider debt consolidation to reduce EMI burden")

    if analysis['emergency_fund_months'] < 3:
        suggestions.append(f"Build emergency fund — target at least 6 months of expenses (Rs.{data['expenses'] * 6:,.0f})")

    # Moderate improvements
    if analysis['savings_rate'] < 0.2 and analysis['savings'] > 0:
        suggestions.append(f"Increase savings rate to 20% — currently at {analysis['savings_rate']:.1%}")

    if analysis['expense_ratio'] > 0.5:
        suggestions.append("Audit monthly expenses and eliminate non-essential spending")

    # Growth suggestions
    if analysis['suggested_sip'] > 0:
        suggestions.append(f"Start a SIP of Rs.{analysis['suggested_sip']:,.0f}/month for long-term wealth creation")

    if analysis['stock_trend'] == 'decreasing' and analysis['stock_volatility'] == 'high':
        suggestions.append("Review your stock portfolio — high volatility with declining trend detected")

    if risk['risk_level'] == 'LOW':
        suggestions.append("Consider diversifying investments into mutual funds, PPF, or NPS")
        suggestions.append("Review and increase your life and health insurance coverage")

    return suggestions
