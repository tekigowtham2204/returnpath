<div align="center">

# 🔄 ReturnPath

### Skill-Gap Engine for Women Re-entering the Workforce

**Maps transferable skills from non-traditional experience, generates confidence-calibrated roadmaps.**

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://python.org)
[![RAG](https://img.shields.io/badge/RAG-Pipeline-orange.svg)](#)
[![Inclusion](https://img.shields.io/badge/Inclusion-DEI-violet.svg)](#)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

</div>

---

## 🧠 Why I Built This

> **Maps transferable skills from non-traditional experience, generates confidence-calibrated roadmaps.**

Most upskilling tools assume continuous employment. ReturnPath doesn't.

A focused fork of the LearnPath methodology for women returning after a career break. It accounts for:
- **Recency bias in JD language** — many JDs penalize gaps even when skills are current
- **Transferable skills from non-traditional experience** — managing a household budget IS project management
- **Confidence calibration** — the roadmap acknowledges where you're stronger than you think

Designed because the gap year penalty is real, but the skills gap is often imagined.

ReturnPath generates a roadmap that says "You already know 60% of this role — here's the focused 40% to bridge." Not "Start from scratch."

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 📊 **Transferable Skill Mapping** | Identifies skills from non-traditional experience that map to JD requirements |
| 🎯 **Recency Bias Detection** | Flags JD language that unfairly penalizes career breaks |
| 📅 **Confidence-Calibrated Roadmap** | Shows what you already know vs. what to learn |
| 💪 **Strength Recognition** | Explicitly names skills you undervalue from break-period experience |
| 🎮 **Demo Mode** | Works without API keys — realistic analysis responses |
| 🔌 **Multi-LLM Backend** | OpenAI, Gemini, Ollama support |

---

## 🚀 Quick Start

```bash
git clone https://github.com/tekigowtham2204/returnpath.git
cd returnpath
python -m venv .venv && .venv\Scripts\activate
pip install -r requirements.txt
streamlit run app.py
```

---

## 🎮 How It Works

1. **Describe your pre-break experience and break-period activities**
2. **Paste the target job description**
3. **The engine maps transferable skills and detects recency bias**
4. **Get a confidence-calibrated roadmap showing strength areas**
5. **Focused learning plan for the actual gaps, not imagined ones**

---

## 📁 Project Structure

```
returnpath/
├── app.py                          # Streamlit entry point
├── src/
│   ├── core/
│   │   ├── skill_mapper.py        # Transferable skill extraction and mapping engine
│   │   └── roadmap.py             # Confidence-calibrated roadmap generation
│   └── llm/
│       └── base.py                 # LLM abstraction layer
├── requirements.txt
├── .env.example
├── .gitignore
└── LICENSE
```

---

## 🛠️ Stack

RAG · Bias Detection · LLM Fine-tuning · Python

---

## 👤 Author

**Gowtham Bhaskar Teki**
- GitHub: [@tekigowtham2204](https://github.com/tekigowtham2204)
- LinkedIn: [gowthambhaskar](https://linkedin.com/in/gowthambhaskar)

---

## 📄 License

MIT License — see [LICENSE](LICENSE) for details.
