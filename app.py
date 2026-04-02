import streamlit as st
import threading
from main import run_financial_analysis
from utils.helpers import (
    format_currency, format_months,
    get_risk_color, get_health_color, parse_stock_prices
)
from utils.pdf_generator import generate_pdf

st.set_page_config(page_title="FinGuard AI", page_icon="💰", layout="centered")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700;800&display=swap');
@import url('https://fonts.googleapis.com/css2?family=Material+Symbols+Rounded:opsz,wght,FILL,GRAD@24,400,1,0');

html, body, [class*="css"] { font-family: 'Poppins', sans-serif !important; }

.stApp {
    background: linear-gradient(135deg, #1a1040 0%, #0f0c29 50%, #0d1b3e 100%);
    min-height: 100vh;
}
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 2.5rem 2rem !important; max-width: 860px !important; }

/* Material Icons base */
.mi {
    font-family: 'Material Symbols Rounded';
    font-style: normal;
    font-weight: normal;
    font-size: 1rem;
    line-height: 1;
    vertical-align: middle;
    display: inline-block;
    font-variation-settings: 'FILL' 1, 'wght' 400, 'GRAD' 0, 'opsz' 24;
}
.mi-lg { font-size: 2rem; }
.mi-sm { font-size: 0.85rem; }

/* Keyframes */
@keyframes floatUp    { from { opacity:0; transform:translateY(40px); } to { opacity:1; transform:translateY(0); } }
@keyframes shimmerText{ from { background-position:-200% center; } to { background-position:200% center; } }
@keyframes slideUp    { from { opacity:0; transform:translateY(30px); } to { opacity:1; transform:translateY(0); } }
@keyframes popIn      { 0%{opacity:0;transform:scale(0.85);} 70%{transform:scale(1.03);} 100%{opacity:1;transform:scale(1);} }
@keyframes iconFloat  { 0%,100%{transform:translateY(0) rotate(0deg);} 33%{transform:translateY(-10px) rotate(-3deg);} 66%{transform:translateY(-5px) rotate(3deg);} }
@keyframes cardHover  { 0%,100%{transform:translateY(0);} 50%{transform:translateY(-4px);} }
@keyframes badgeGlow  { 0%,100%{box-shadow:0 0 8px rgba(108,99,255,0.4);} 50%{box-shadow:0 0 20px rgba(108,99,255,0.9),0 0 40px rgba(74,144,226,0.4);} }
@keyframes fadeInScale{ from{opacity:0;transform:scale(0.92) translateY(20px);} to{opacity:1;transform:scale(1) translateY(0);} }

/* Header */
.header-card {
    position: relative;
    background: linear-gradient(135deg, #6C63FF 0%, #8b5cf6 50%, #4A90E2 100%);
    border: 1px solid rgba(255,255,255,0.15);
    border-radius: 32px;
    padding: 3.5rem 2.5rem 3rem;
    text-align: center;
    margin-bottom: 2rem;
    backdrop-filter: blur(24px);
    box-shadow: 0 0 0 1px rgba(255,255,255,0.1) inset, 0 0 80px rgba(108,99,255,0.7), 0 0 160px rgba(108,99,255,0.35), 0 20px 60px rgba(0,0,0,0.5);
    animation: fadeInScale 0.8s cubic-bezier(0.16,1,0.3,1) forwards, cardHover 6s ease-in-out 1s infinite;
    overflow: hidden;
}
.header-icon {
    display: flex; align-items: center; justify-content: center;
    width: 72px; height: 72px; margin: 0 auto 1.2rem;
    background: rgba(255,255,255,0.15);
    border: 1px solid rgba(255,255,255,0.3);
    border-radius: 20px;
    animation: iconFloat 3s ease-in-out 0.8s infinite;
    box-shadow: 0 0 24px rgba(255,255,255,0.15);
}
.header-title {
    font-size: 3.4rem; font-weight: 800; margin: 0 0 0.7rem; line-height: 1.1; letter-spacing: -0.03em;
    background: linear-gradient(90deg, #fff 0%, #e0d7ff 40%, #fff 100%);
    background-size: 250% auto;
    -webkit-background-clip: text; -webkit-text-fill-color: transparent; background-clip: text;
    animation: floatUp 0.7s ease 0.15s both, shimmerText 5s linear 1s infinite;
}
.header-subtitle {
    font-size: 1.05rem; color: rgba(255,255,255,0.75); margin: 0 0 1.8rem; font-weight: 400;
    animation: floatUp 0.7s ease 0.3s both;
}
.header-badge {
    display: inline-flex; align-items: center; gap: 0.4rem;
    background: rgba(255,255,255,0.15); border: 1px solid rgba(255,255,255,0.35);
    color: #fff; padding: 0.45rem 1.6rem; border-radius: 50px;
    font-size: 0.8rem; font-weight: 600; letter-spacing: 0.06em;
    animation: popIn 0.6s cubic-bezier(0.34,1.56,0.64,1) 0.5s both, badgeGlow 2.5s ease-in-out 1.2s infinite;
}

/* Input card */
.input-card {
    background: rgba(255,255,255,0.04);
    border: 1px solid rgba(108,99,255,0.25);
    border-radius: 16px; padding: 1.2rem 1.5rem 0.5rem;
    margin-bottom: 1rem; backdrop-filter: blur(16px);
    animation: floatUp 0.7s ease 0.3s both;
    transition: border-color 0.3s ease, box-shadow 0.3s ease;
}
.input-card:hover { border-color: rgba(108,99,255,0.5); box-shadow: 0 4px 20px rgba(108,99,255,0.1); }
.input-card-title {
    font-size: 0.72rem; font-weight: 700; color: #6C63FF;
    text-transform: uppercase; letter-spacing: 0.15em; margin-bottom: 0.8rem;
    display: flex; align-items: center; gap: 0.4rem;
}

/* Inputs */
div[data-testid="stNumberInput"] input,
div[data-testid="stTextInput"]   input {
    background: #1a1535 !important;
    border: 1px solid rgba(108,99,255,0.25) !important;
    border-radius: 10px !important; color: #ffffff !important;
    font-family: 'Poppins', sans-serif !important;
    font-size: 0.9rem !important; padding: 0.6rem 0.9rem !important;
    transition: all 0.25s ease !important;
}
div[data-testid="stNumberInput"] input:focus,
div[data-testid="stTextInput"]   input:focus {
    border-color: #6C63FF !important;
    box-shadow: 0 0 0 2px rgba(108,99,255,0.2) !important;
    background: #1e1a3f !important; outline: none !important;
}
div[data-testid="stNumberInput"] input:hover,
div[data-testid="stTextInput"]   input:hover { border-color: rgba(108,99,255,0.5) !important; }
div[data-baseweb="input"], div[data-baseweb="base-input"] { background: #1a1535 !important; border-radius: 10px !important; }
label { color: #8b90b0 !important; font-size: 0.82rem !important; font-weight: 500 !important; font-family: 'Poppins', sans-serif !important; }

/* Button */
div[data-testid="stButton"] button {
    background: linear-gradient(135deg, #6C63FF 0%, #4A90E2 100%) !important;
    color: #fff !important; border: none !important; border-radius: 50px !important;
    font-family: 'Poppins', sans-serif !important; font-weight: 700 !important;
    font-size: 1rem !important; letter-spacing: 0.04em !important;
    padding: 0.85rem 2rem !important; width: 100% !important;
    transition: all 0.3s ease !important;
    box-shadow: 0 4px 20px rgba(108,99,255,0.35) !important;
}
div[data-testid="stButton"] button:hover { transform: translateY(-3px) scale(1.02) !important; box-shadow: 0 12px 40px rgba(108,99,255,0.55) !important; }
div[data-testid="stButton"] button:active { transform: scale(0.98) !important; }

/* Output */
.output-card { background: transparent; border: none; padding: 0; margin-top: 1rem; animation: slideUp 0.6s ease forwards; }
.output-card-title {
    font-size: 0.78rem; font-weight: 700; color: #6C63FF;
    text-transform: uppercase; letter-spacing: 0.15em; margin-bottom: 1rem;
    display: flex; align-items: center; gap: 0.4rem;
}

/* Risk badge */
.risk-badge {
    display: inline-flex; align-items: center; gap: 0.5rem;
    padding: 0.5rem 1.4rem; border-radius: 50px;
    font-weight: 700; font-size: 0.95rem; margin-bottom: 1rem;
    animation: popIn 0.5s ease forwards;
}
.risk-HIGH   { background: rgba(255,77,109,0.15);  border: 1.5px solid #ff4d6d; color: #ff4d6d; }
.risk-MEDIUM { background: rgba(255,184,48,0.15);  border: 1.5px solid #ffb830; color: #ffb830; }
.risk-LOW    { background: rgba(0,212,170,0.15);   border: 1.5px solid #00d4aa; color: #00d4aa; }

/* Score bar */
.score-wrap { background: rgba(255,255,255,0.07); border-radius: 50px; height: 8px; margin: 0.8rem 0 1.5rem; overflow: hidden; }
.score-fill { height: 100%; border-radius: 50px; background: linear-gradient(90deg, #6C63FF, #4A90E2); }

/* Metric grid */
.metric-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 1rem; margin-bottom: 1.5rem; }
.metric-box {
    background: rgba(108,99,255,0.07); border: 1px solid rgba(108,99,255,0.18);
    border-radius: 16px; padding: 1.1rem 1.3rem;
    transition: all 0.3s ease; animation: slideUp 0.5s ease forwards;
}
.metric-box:hover { background: rgba(108,99,255,0.14); border-color: rgba(108,99,255,0.45); transform: translateY(-2px); }
.metric-box-label { font-size: 0.72rem; color: #7880a0; font-weight: 600; text-transform: uppercase; letter-spacing: 0.08em; display: flex; align-items: center; gap: 0.3rem; }
.metric-box-value { font-size: 1.25rem; font-weight: 700; color: #fff; margin-top: 0.3rem; }
.metric-box-value.positive { color: #00d4aa; }
.metric-box-value.negative { color: #ff4d6d; }

/* Rows */
.insight-row    { background: rgba(108,99,255,0.07); border-left: 3px solid #6C63FF; border-radius: 0 12px 12px 0; padding: 0.85rem 1.1rem; margin-bottom: 0.6rem; font-size: 0.88rem; color: #c0c8e0; display: flex; align-items: flex-start; gap: 0.5rem; animation: slideUp 0.4s ease forwards; }
.suggestion-row { background: rgba(0,212,170,0.07);   border-left: 3px solid #00d4aa; border-radius: 0 12px 12px 0; padding: 0.85rem 1.1rem; margin-bottom: 0.6rem; font-size: 0.88rem; color: #c0c8e0; display: flex; align-items: flex-start; gap: 0.5rem; animation: slideUp 0.4s ease forwards; }
.urgent-row     { background: rgba(255,77,109,0.07);  border-left: 3px solid #ff4d6d; border-radius: 0 12px 12px 0; padding: 0.85rem 1.1rem; margin-bottom: 0.6rem; font-size: 0.88rem; color: #c0c8e0; display: flex; align-items: flex-start; gap: 0.5rem; }
.reason-row     { background: rgba(255,184,48,0.07);  border-left: 3px solid #ffb830; border-radius: 0 12px 12px 0; padding: 0.85rem 1.1rem; margin-bottom: 0.6rem; font-size: 0.88rem; color: #c0c8e0; display: flex; align-items: flex-start; gap: 0.5rem; }

/* Section label */
.sec-label { font-size: 0.75rem; font-weight: 700; color: #6C63FF; text-transform: uppercase; letter-spacing: 0.12em; margin: 1.4rem 0 0.7rem; display: flex; align-items: center; gap: 0.4rem; }
.sec-divider { border: none; border-top: 1px solid rgba(108,99,255,0.12); margin: 1.5rem 0; }

/* AI report */
.ai-report { background: rgba(108,99,255,0.06); border: 1px solid rgba(108,99,255,0.2); border-radius: 16px; padding: 1.5rem; color: #c0c8e0; line-height: 1.9; font-size: 0.88rem; animation: slideUp 0.6s ease forwards; }

/* Download button */
div[data-testid="stDownloadButton"] button {
    background: transparent !important;
    color: #6C63FF !important;
    border: 1.5px solid #6C63FF !important;
    border-radius: 50px !important;
    font-family: 'Poppins', sans-serif !important;
    font-weight: 600 !important;
    font-size: 0.95rem !important;
    padding: 0.75rem 2rem !important;
    width: 100% !important;
    transition: all 0.3s ease !important;
}
div[data-testid="stDownloadButton"] button:hover {
    background: #6C63FF !important;
    color: #ffffff !important;
    box-shadow: 0 8px 25px rgba(108,99,255,0.45) !important;
    transform: translateY(-2px) !important;
}
.footer { text-align: center; color: #3a3a5c; font-size: 0.75rem; padding: 2rem 0 1rem; }

/* Hide empty wrappers */
.stMarkdown p:empty, .stMarkdown div:empty { display: none !important; }
</style>
""", unsafe_allow_html=True)


# ── 1. HEADER ─────────────────────────────────────────────────────────────────
st.markdown("""
<div class="header-card">
    <div class="header-icon">
        <svg width="36" height="36" viewBox="0 0 24 24" fill="none">
            <path d="M12 2L2 7L12 12L22 7L12 2Z" stroke="rgba(255,255,255,0.9)" stroke-width="1.8" stroke-linejoin="round"/>
            <path d="M2 17L12 22L22 17"           stroke="rgba(255,255,255,0.7)" stroke-width="1.8" stroke-linejoin="round"/>
            <path d="M2 12L12 17L22 12"           stroke="rgba(255,255,255,0.8)" stroke-width="1.8" stroke-linejoin="round"/>
        </svg>
    </div>
    <h1 class="header-title">FinGuard AI</h1>
    <p class="header-subtitle">Multi-Agent Financial Analysis &amp; Reporting System</p>
    <span class="header-badge">
        <span class="mi mi-sm">bolt</span>
        LLaMA 3.1 &nbsp;&bull;&nbsp; 5 AI Agents &nbsp;&bull;&nbsp; Real-time Analysis
    </span>
</div>
""", unsafe_allow_html=True)


# ── 2. INPUT CARD ─────────────────────────────────────────────────────────────
st.markdown("""
<div class="input-card">
    <div class="input-card-title">
        <span class="mi">edit_note</span> Enter Your Details
    </div>
</div>
""", unsafe_allow_html=True)

col1, col2 = st.columns(2)
with col1:
    income = st.number_input("Monthly Income (Rs.)", min_value=0.0, step=1000.0, value=50000.0,
                              help="Your total monthly take-home income")
with col2:
    emi = st.number_input("Total Monthly EMI (Rs.)", min_value=0.0, step=500.0, value=15000.0,
                           help="Sum of all loan EMIs")

expenses = st.number_input("Monthly Expenses (Rs.)", min_value=0.0, step=500.0, value=20000.0,
                            help="Groceries, bills, subscriptions, etc.")
stock_input = ""


# ── 3. BUTTON ─────────────────────────────────────────────────────────────────
analyze = st.button("Analyze My Finances", use_container_width=True)


# ── 4. OUTPUT ─────────────────────────────────────────────────────────────────
if analyze:
    if income <= 0:
        st.markdown('<div class="urgent-row"><span class="mi">cancel</span> Please enter a valid income greater than 0.</div>', unsafe_allow_html=True)
        st.stop()
    if emi >= income:
        st.markdown('<div class="urgent-row"><span class="mi">warning</span> EMI equals or exceeds income — critical financial situation.</div>', unsafe_allow_html=True)
    elif emi + expenses > income:
        st.markdown('<div class="reason-row"><span class="mi">info</span> Total outflow exceeds income. You are in a deficit.</div>', unsafe_allow_html=True)

    stock_prices = parse_stock_prices(stock_input) if stock_input else []

    with st.spinner("Running financial analysis..."):
        result = run_financial_analysis(income, emi, expenses, stock_prices, use_ai=False)

    if 'error' in result:
        st.markdown(f'<div class="urgent-row"><span class="mi">cancel</span> {result["error"]}</div>', unsafe_allow_html=True)
        st.stop()

    summary = result['financial_summary']
    risk    = result['risk_assessment']

    st.markdown("""
    <div class="output-card">
        <div class="output-card-title"><span class="mi">analytics</span> AI Detailed Report</div>
    </div>
    """, unsafe_allow_html=True)

    # Risk badge
    risk_icons = {'HIGH': 'dangerous', 'MEDIUM': 'warning', 'LOW': 'check_circle'}
    risk_icon  = risk_icons.get(risk['risk_level'], 'info')
    st.markdown(f"""
        <div class="risk-badge risk-{risk['risk_level']}">
            <span class="mi">{risk_icon}</span> {risk['risk_level']} RISK
        </div>
        <div style="font-size:0.82rem; color:#7880a0; margin-bottom:0.3rem;">
            <span class="mi mi-sm">favorite</span>
            Health: {risk['health_label']} &nbsp;|&nbsp; Score: <strong style="color:#fff">{risk['risk_score']}/100</strong>
        </div>
        <div class="score-wrap"><div class="score-fill" style="width:{risk['risk_score']}%;"></div></div>
    """, unsafe_allow_html=True)

    # Metric grid
    savings_class = "positive" if summary['savings'] > 0 else "negative"
    st.markdown(f"""
    <div class="metric-grid">
        <div class="metric-box">
            <div class="metric-box-label"><span class="mi">payments</span> Monthly Income</div>
            <div class="metric-box-value">{format_currency(summary['income'])}</div>
        </div>
        <div class="metric-box">
            <div class="metric-box-label"><span class="mi">account_balance</span> Total EMI</div>
            <div class="metric-box-value">{format_currency(summary['emi'])}</div>
        </div>
        <div class="metric-box">
            <div class="metric-box-label"><span class="mi">shopping_cart</span> Expenses</div>
            <div class="metric-box-value">{format_currency(summary['expenses'])}</div>
        </div>
        <div class="metric-box">
            <div class="metric-box-label"><span class="mi">savings</span> Savings</div>
            <div class="metric-box-value {savings_class}">{format_currency(summary['savings'])}</div>
        </div>
        <div class="metric-box">
            <div class="metric-box-label"><span class="mi">percent</span> EMI Ratio</div>
            <div class="metric-box-value">{summary['emi_ratio']}</div>
        </div>
        <div class="metric-box">
            <div class="metric-box-label"><span class="mi">trending_up</span> Savings Rate</div>
            <div class="metric-box-value">{summary['savings_rate']}</div>
        </div>
        <div class="metric-box">
            <div class="metric-box-label"><span class="mi">receipt_long</span> Expense Ratio</div>
            <div class="metric-box-value">{summary['expense_ratio']}</div>
        </div>
        <div class="metric-box">
            <div class="metric-box-label"><span class="mi">shield</span> Emergency Fund</div>
            <div class="metric-box-value">{format_months(summary['emergency_fund_months'])}</div>
        </div>
        <div class="metric-box">
            <div class="metric-box-label"><span class="mi">show_chart</span> Suggested SIP</div>
            <div class="metric-box-value positive">{format_currency(summary['suggested_sip'])}</div>
        </div>

    </div>
    """, unsafe_allow_html=True)

    # Risk factors
    if risk['reasons']:
        st.markdown('<hr class="sec-divider">', unsafe_allow_html=True)
        st.markdown('<div class="sec-label"><span class="mi">warning</span> Risk Factors</div>', unsafe_allow_html=True)
        for r in risk['reasons']:
            st.markdown(f'<div class="reason-row"><span class="mi">error_outline</span> {r}</div>', unsafe_allow_html=True)

    # Insights
    st.markdown('<hr class="sec-divider">', unsafe_allow_html=True)
    st.markdown('<div class="sec-label"><span class="mi">lightbulb</span> Insights</div>', unsafe_allow_html=True)
    for insight in result['insights']:
        st.markdown(f'<div class="insight-row"><span class="mi">info</span> {insight}</div>', unsafe_allow_html=True)

    # Suggestions
    st.markdown('<hr class="sec-divider">', unsafe_allow_html=True)
    st.markdown('<div class="sec-label"><span class="mi">task_alt</span> Recommendations</div>', unsafe_allow_html=True)
    for s in result['suggestions']:
        css  = "urgent-row" if s.startswith("URGENT") else "suggestion-row"
        icon = "priority_high" if s.startswith("URGENT") else "check_circle"
        st.markdown(f'<div class="{css}"><span class="mi">{icon}</span> {s}</div>', unsafe_allow_html=True)

    # AI Report — load separately after main results
    st.markdown('<hr class="sec-divider">', unsafe_allow_html=True)
    st.markdown('<div class="sec-label"><span class="mi">smart_toy</span> AI Detailed Analysis</div>', unsafe_allow_html=True)
    with st.spinner("Generating AI report..."):
        from agents.ai_report_agent import generate_ai_report
        try:
            ai_report = generate_ai_report(result)
            st.markdown(f'<div class="ai-report">{ai_report}</div>', unsafe_allow_html=True)
        except Exception as e:
            st.markdown(f'<div class="reason-row"><span class="mi">warning</span> AI report unavailable: {e}</div>', unsafe_allow_html=True)
            ai_report = ''

    # PDF Download
    st.markdown('<hr class="sec-divider">', unsafe_allow_html=True)
    pdf_bytes = generate_pdf(
        summary     = summary,
        risk        = risk,
        insights    = result['insights'],
        suggestions = result['suggestions'],
        ai_report   = ai_report
    )
    st.download_button(
        label     = "Download Report as PDF",
        data      = pdf_bytes,
        file_name = "finguard_report.pdf",
        mime      = "application/pdf",
        use_container_width = True
    )

    # Footer
    st.markdown("""
    <div class="footer">
        FinGuard AI &nbsp;&bull;&nbsp; Built with Python, Streamlit &amp; Groq &nbsp;&bull;&nbsp; Multi-Agent Financial Analysis
    </div>
    """, unsafe_allow_html=True)
