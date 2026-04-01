from agents.data_agent import process_input
from agents.analysis_agent import analyze_finances
from agents.risk_agent import assess_risk
from agents.insight_agent import generate_insights
from agents.report_agent import generate_report

def run_financial_analysis(income, emi, expenses, stock_prices=None):
    data = process_input(income, emi, expenses, stock_prices)
    analysis = analyze_finances(data)
    risk = assess_risk(analysis)
    insights = generate_insights(data, analysis, risk)
    report = generate_report(data, analysis, risk, insights)
    return report
