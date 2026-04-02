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

    prompt = f"""Financial advisor. 150 words max.
Income: Rs.{summary['income']:,.0f}, EMI: Rs.{summary['emi']:,.0f}, Expenses: Rs.{summary['expenses']:,.0f}, Savings: Rs.{summary['savings']:,.0f}, Risk: {risk['risk_level']} ({risk['risk_score']}/100).
Give: 1) Health (1 line) 2) Top 2 risks 3) Top 3 actions 4) One goal."""

    logger.info("Sending request to Groq API...")
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.3,
        max_tokens=180
    )

    return response.choices[0].message.content
