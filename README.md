# ⚡ CodePilot AI — Multi-Agent AI Coding Assistant

CodePilot AI is a production-ready Multi-Agent AI Coding Assistant built with **Python**, **Streamlit**, **Google Gemini API**, and **MySQL**. It provides a premium SaaS dark theme UI inspired by ChatGPT, Cursor AI, GitHub Copilot, and Blackbox AI.

---

## 📁 Project Structure

```
CodePilot_AI/
│── app.py                      # Main Streamlit application entry point
│── config.py                   # Configuration, Gemini API & MySQL settings
│── database.py                 # MySQL connector with SQLite automatic fallback
│── requirements.txt            # Python dependencies
│── README.md                   # Complete documentation
│
├── agents/
│      prompt_agent.py          # Agent 1: Prompt Understanding Agent
│      code_generation_agent.py # Agent 2: Code Generation Agent
│      explanation_agent.py     # Agent 3: Code Explanation Agent
│
├── pages/
│      dashboard.py             # Streamlit Dashboard UI
│
├── assets/
│      README.md                # Brand assets
│
├── styles/
│      style.css                # Premium ChatGPT/Cursor dark glassmorphism CSS
│
└── utils/
       helper.py                # CSS injector, JSON parser, and Gemini API client
```

---

## 🤖 Multi-Agent Architecture

```
User Input ➔ Prompt Understanding Agent ➔ Code Generation Agent ➔ Code Explanation Agent ➔ Streamlit Tabs
```

1. **Agent 1: Prompt Understanding Agent (`agents/prompt_agent.py`)**
   - Analyzes prompt, detects intent (Generate, Explain, Debug, Review, Optimize, Convert), topic, programming language, difficulty, and outputs structured classification JSON.
   - *Rule*: Never generates or explains code.

2. **Agent 2: Code Generation Agent (`agents/code_generation_agent.py`)**
   - Takes Agent 1 JSON specification, generates clean production code with optimized code, test cases, edge cases, sample input/output, documentation, and Big-O complexity metadata in structured JSON.
   - *Rule*: Never explains code or dry runs.

3. **Agent 3: Code Explanation Agent (`agents/explanation_agent.py`)**
   - Takes Agent 2 code output and produces line-by-line algorithm explanations, variable mappings, step-by-step dry run trace execution, and beginner learning tips.
   - *Rule*: Never regenerates code.

---

## 🛠️ Quickstart & Execution

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Launch application
streamlit run app.py
```

### ⚙️ Gemini API Key Setup
- Enter your Gemini API key in the sidebar **Settings & API Config** panel or set the `GEMINI_API_KEY` environment variable in `.env`.
- If no key is provided, the application runs using an advanced built-in multi-agent simulation engine so it operates out-of-the-box!


---

## PDF Export

The dashboard **Download PDF** button exports a complete coding report containing generated code, optimized code, explanation, test cases, edge cases, complexity analysis, dry run details, sample I/O, and documentation.
