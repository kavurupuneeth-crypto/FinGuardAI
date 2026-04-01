import os
import logging
from groq import Groq
from dotenv import load_dotenv

load_dotenv()
logger = logging.getLogger(__name__)

def generate_ai_report(report):
    """Sends enriched financial data to Groq and returns a detailed AI-generated report"""
    api_key = os.getenv("GROK_API_KEY")
    if not api_key:
        raise ValueError("GROK_API_KEY is missing from .env file")

    client = Groq(api_key=api_key, timeout=30.0)

    summary = report['financial_summary']
    risk = report['risk_assessment']

    prompt = f"""You are a professional financial advisor. Analyze this financial profile and give a concise, actionable report.

Financial Profile:
- Monthly Income: Rs.{summary['income']:,.0f}
- Monthly EMI: Rs.{summary['emi']:,.0f} ({summary['emi_ratio']} of income)
- Monthly Expenses: Rs.{summary['expenses']:,.0f} ({summary['expense_ratio']} of income)
- Monthly Savings: Rs.{summary['savings']:,.0f} (Savings Rate: {summary['savings_rate']})
- Emergency Fund Coverage: {summary['emergency_fund_months']} months
- Suggested SIP: Rs.{summary['suggested_sip']:,.0f}/month
- Stock Trend: {summary['stock_trend']} (Volatility: {summary['stock_volatility']})
- Risk Score: {risk['risk_score']}/100 | Risk Level: {risk['risk_level']} | Health: {risk['health_label']}

Provide:
1) Financial Health Summary (2-3 lines)
2) Top 3 Risk Concerns
3) 5 Specific Actionable Recommendations
4) Short-term Goals (next 3 months)
5) Long-term Goals (1-3 years)

Be direct, specific, and use simple language."""

    logger.info("Sending request to Groq API...")
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7,
        max_tokens=600
    )

    return response.choices[0].message.content
