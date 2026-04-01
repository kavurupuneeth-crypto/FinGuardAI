# 💰 FinGuard AI

A multi-agent financial analysis system built with Python and Streamlit.

## 🚀 Getting Started

```bash
pip install -r requirements.txt
streamlit run app.py
```

## 🏗️ Project Structure

```
finguard_ai/
├── app.py                  # Streamlit UI
├── main.py                 # Agent orchestrator
├── agents/
│   ├── data_agent.py       # Structures user input
│   ├── analysis_agent.py   # Calculates financial metrics
│   ├── risk_agent.py       # Assesses risk level
│   ├── insight_agent.py    # Generates human-readable insights
│   └── report_agent.py     # Combines all outputs
├── utils/
│   └── helpers.py          # Formatting utilities
└── requirements.txt
```

## 🤖 Agents Overview

| Agent | Responsibility |
|---|---|
| Data Agent | Validates and structures raw input |
| Analysis Agent | EMI ratio, savings, stock trend |
| Risk Agent | High / Medium / Low risk classification |
| Insight Agent | Human-readable financial explanations |
| Report Agent | Final structured report + suggestions |

## 👥 Team Branches

| Branch | Owner | Focus |
|---|---|---|
| `feature/ui` | Member 1 | Streamlit UI improvements |
| `feature/analysis` | Member 2 | Analysis & Risk agents |
| `feature/insights` | Member 3 | Insight & Report agents |
| `feature/utils` | Member 4 | Helpers, charts, exports |

## 🔀 Branch Workflow

```bash
# Start your work
git checkout develop
git pull origin develop
git checkout -b feature/your-feature

# Save your work
git add .
git commit -m "feat: your change description"
git push origin feature/your-feature

# Then open a Pull Request → develop on GitHub
```
