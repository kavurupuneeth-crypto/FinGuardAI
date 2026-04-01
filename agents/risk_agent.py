def assess_risk(analysis):
    """Weighted risk scoring system based on multiple financial indicators"""
    emi_ratio = analysis['emi_ratio']
    savings = analysis['savings']
    expense_ratio = analysis['expense_ratio']
    emergency_fund_months = analysis['emergency_fund_months']

    risk_score = 100
    reasons = []

    # EMI ratio deductions
    if emi_ratio > 0.4:
        risk_score -= 35
        reasons.append(f"Severe EMI burden — {emi_ratio:.1%} of income goes to EMI (limit: 40%)")
    elif emi_ratio > 0.25:
        risk_score -= 20
        reasons.append(f"High EMI ratio — {emi_ratio:.1%} of income goes to EMI (recommended: under 25%)")

    # Savings deductions
    if savings < 0:
        risk_score -= 30
        reasons.append(f"Negative savings — you are spending ₹{abs(savings):,.0f} more than you earn")
    elif savings == 0:
        risk_score -= 20
        reasons.append("Zero savings — no money left after EMI and expenses")
    elif analysis['savings_rate'] < 0.1:
        risk_score -= 10
        reasons.append(f"Low savings rate — only {analysis['savings_rate']:.1%} of income saved (recommended: 20%+)")

    # Expense ratio deductions
    if expense_ratio > 0.6:
        risk_score -= 20
        reasons.append(f"High expense ratio — {expense_ratio:.1%} of income spent on expenses (limit: 60%)")

    # Emergency fund deductions
    if emergency_fund_months < 1:
        risk_score -= 15
        reasons.append("Critical: Less than 1 month emergency fund coverage")
    elif emergency_fund_months < 3:
        risk_score -= 10
        reasons.append(f"Low emergency fund — only {emergency_fund_months:.1f} months coverage (recommended: 6 months)")

    risk_score = max(0, risk_score)

    # Risk level classification
    if risk_score >= 75:
        risk_level = 'LOW'
    elif risk_score >= 50:
        risk_level = 'MEDIUM'
    else:
        risk_level = 'HIGH'

    # Financial health label (bonus)
    if risk_score >= 80:
        health_label = 'Excellent'
    elif risk_score >= 60:
        health_label = 'Stable'
    else:
        health_label = 'Critical'

    return {
        'risk_score': risk_score,
        'risk_level': risk_level,
        'health_label': health_label,
        'reasons': reasons,
        # kept for backward compatibility with insight_agent and report_agent
        'flags': reasons
    }
