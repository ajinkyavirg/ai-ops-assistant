# 🤖 AI Ops Assistant

AI-powered incident analysis and resolution assistant for cloud operations teams.

## 🎯 Purpose

Automates incident analysis by:
- Analyzing incident descriptions
- Suggesting potential root causes
- Searching relevant KB articles
- Generating step-by-step resolution plans

## 🛠️ Tech Stack

- **CrewAI** - Multi-agent orchestration
- **Ollama** - Local LLM inference
- **LangChain** - LLM tooling
- **Python 3.12**

## 📁 Project Structure
ai-ops-assistant/
├── incident_analyzer/ # Main application code (main.py, agents.py)
├── data/ # Sample incidents & KBs
├── tests/ # Unit tests
└── docs/ # Documentation


## 🚀 Setup
```bash
# Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
# source venv/bin/activate  # Linux / macOS

# Install dependencies
pip install -r requirements.txt

# Install Ollama (for local LLM)
# Download from: https://ollama.com/download

💡 Example Usage
python main.py
# Enter incident ID when prompted (or press Enter for default)

📊 Features
Phase 1 (Current - fully working)

✅ Incident analyzer agent

✅ Knowledge base search integration

✅ Root cause analysis agent

✅ Resolution plan generator

✅ Crew multi-agent orchestration with task tracing

✅ Rate-limit safe and retry/backoff support for agents

✅ Optional task delays between agents

Phase 2 (Planned)

⬜ Alert correlation

⬜ Priority prediction

⬜ Team assignment suggestion

⬜ Web interface / dashboard

🔒 Security

Uses sample data only

No real company information

Mock API integrations

Safe for public GitHub sharing

📫 Author

@ajinkyavirg