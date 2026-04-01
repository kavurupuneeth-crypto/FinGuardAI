import logging
logging.basicConfig(level=logging.INFO, format='%(levelname)s - %(name)s - %(message)s')

from agents.data_agent import process_input
from agents.analysis_agent import analyze_finances
from agents.risk_agent import assess_risk
from agents.insight_agent import generate_insights
from agents.report_agent import generate_report
from agents.ai_report_agent import generate_ai_report

def run_financial_analysis(income, emi, expenses, stock_prices=None, use_ai=False):
    """Main orchestrator that connects all agents"""
    try:
        data = process_input(income, emi, expenses, stock_prices)
    except Exception as e:
        return {'error': f"Data processing failed: {str(e)}"}

    try:
        analysis = analyze_finances(data)
    except Exception as e:
        return {'error': f"Analysis failed: {str(e)}"}

    try:
        risk = assess_risk(analysis)
    except Exception as e:
        return {'error': f"Risk assessment failed: {str(e)}"}

    try:
        insights = generate_insights(data, analysis, risk)
        report = generate_report(data, analysis, risk, insights)
    except Exception as e:
        return {'error': f"Report generation failed: {str(e)}"}

    if use_ai:
        try:
            report['ai_report'] = generate_ai_report(report)
        except Exception as e:
            report['ai_report'] = f"AI report unavailable: {str(e)}"

    # Structured final output
    return {
        **report,
        'analysis': analysis,
        'risk': risk
    }

if __name__ == "__main__":
    result = run_financial_analysis(
        income=50000,
        emi=15000,
        expenses=20000,
        stock_prices=[100, 105, 110],
        use_ai=False
    )

    if 'error' in result:
        print(f"Error: {result['error']}")
    else:
        risk = result['risk']
        analysis = result['analysis']

        print("=== Financial Analysis Report ===\n")
        print(f"Risk Level  : {risk['risk_level']}")
        print(f"Risk Score  : {risk['risk_score']} / 100")
        print(f"Health Label: {risk['health_label']}\n")

        print("Financial Summary:")
        print(f"  Disposable Income   : Rs.{analysis['disposable_income']:,.2f}")
        print(f"  Savings             : Rs.{analysis['savings']:,.2f}")
        print(f"  Savings Rate        : {analysis['savings_rate']:.1%}")
        print(f"  EMI Ratio           : {analysis['emi_ratio']:.1%}")
        print(f"  Expense Ratio       : {analysis['expense_ratio']:.1%}")
        print(f"  Emergency Fund      : {analysis['emergency_fund_months']} months")
        print(f"  Stock Trend         : {analysis['stock_trend']}\n")

        print("Risk Reasons:")
        for reason in risk['reasons']:
            print(f"  >> {reason}")

        print("\nInsights:")
        for insight in result['insights']:
            print(f"  - {insight}")

        print("\nSuggestions:")
        for suggestion in result['suggestions']:
            print(f"  - {suggestion}")
