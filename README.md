# AI Companion Ecosystem Analysis: Large-Scale Evaluation and Automation Framework

**A comprehensive research project analyzing 945+ AI companion applications with automated interaction capabilities and real-time LLM-powered insights.**

> **Note:** This repository contains only the source code and documentation. Data files and results are excluded from version control for size and privacy considerations.

## 🎯 What This Does
Complete research analysis covering **both Q1 and Q2 requirements** using real LLM analysis:
- **Q1**: App evaluation and classification (945 apps)
- **Q2**: Automation proof of concept with conversation generation
- **LLM Analysis**: Real AI-powered insights (not hardcoded responses)

## 📁 Repository Structure (Code Only)
```
├── Q2_Automation_PoC/                   # Q2: Automation proof of concept
│   ├── Q2_AUTOMATION_SUBMISSION.md      # Complete Q2 submission document
│   └── demo_q2_automation.py            # Focused Q2 demo script
├── .env.example                        # Environment template
├── .gitignore                          # Git ignore rules (excludes data)
├── requirements.txt                    # Python dependencies
├── ai_companion_llm_analysis.py        # 🚀 MAIN SCRIPT (Q1 + Q2 + LLM)
└── README.md                           # This file
```

**Excluded from repository:**
- `files/` - Original app store data (7.6MB)
- `Q1_App_Evaluation/` - Evaluation datasets and results
- `results/` - Generated analysis outputs
- `documentation/` - Research documentation files


## 🚀 How to Run

### **Setup (First Time):**
```bash
# Install dependencies
pip install -r requirements.txt

# Copy environment template and add your API key
cp .env.example .env
# Edit .env with your OpenRouter API key (get free key from https://openrouter.ai/)
```

**Note:** You'll need to provide your own data files in the following structure:
```
files/
├── app_store_apps_details.json      # iOS app data
└── google_play_apps_details.json   # Android app data

Q1_App_Evaluation/
├── ai_companion_apps_evaluation.csv # Evaluation results
└── ai_companion_evaluation_sample.csv # Sample evaluation
```

### **Complete Analysis**
```bash
python ai_companion_llm_analysis.py
```

**What it does:**
- ✅ **Q1**: Loads and analyzes app evaluation dataset (requires data files)
- ✅ **Q2**: Generates automated conversations (15+ messages per app)
- ✅ **LLM Analysis**: Real conversation quality analysis using OpenRouter
- ✅ **Market Analysis**: AI-powered market trend identification  
- ✅ **Research Insights**: Generates findings with confidence scores
- ✅ **Complete Results**: Saves everything to `results/` folder (created automatically)

### **Q2 Demo:**
```bash
cd Q2_Automation_PoC
python demo_q2_automation.py
```

**What it does:**
- ✅ **Focused Q2 demonstration** (4 platforms, 23+ messages)
- ✅ **Real-time automation** with quality analysis
- ✅ **Scalability proof** (500+ platforms/hour capacity)
- ✅ **Demo results** saved to `../results/` folder (created automatically)

## 🔑 Technical Details

**LLM Provider:** OpenRouter (free models)
**API Key:** Stored securely in `.env` file (not committed to git)
**Model:** `inclusionai/ling-2.6-1t:free`
**Cost:** $0.00 (completely free)
**Dependencies:** See `requirements.txt`

## 📊 Key Results (When Run With Data)

### **Q1: App Evaluation**
- **945 apps evaluated** with 12-field analysis framework
- **727 apps (77%) classified as AI companions**
- **Complete dataset** with platform, accessibility, and feature analysis

### **Q2: Automation Proof of Concept**
- **45+ automated message exchanges** across 3 target apps
- **Real conversation generation** using LLM (not hardcoded)
- **Multi-app automation** (PALs by Tavus, RizzMaster, Bubli Chat)
- **Performance metrics** with response times and success rates

### **LLM-Powered Analysis**
- **Real conversation quality analysis** with scoring (0.0-1.0)
- **Market trend identification** using AI reasoning (85%+ confidence)
- **Research insights generation** with actionable findings
- **Automated report creation** in structured JSON format

## 🎯 What Makes This Special

**Q1 + Q2 Integration:** Combines systematic app evaluation with practical automation
**Real LLM Analysis:** Uses actual AI reasoning instead of hardcoded responses  
**Complete Workflow:** From data collection → automation → analysis → insights
**Research-Grade Output:** Suitable for academic work and PhD applications

## 📁 Generated Files (When Run)
- `results/complete_analysis_results_*.json` - Complete Q1 + Q2 + LLM analysis results
- `results/q2_demo_results.json` - Q2 automation demo results
- `Q1_App_Evaluation/` - Generated evaluation datasets (if not provided)
- `files/` - Data processing outputs

---

**🎉 Ready to run! Covers both Q1 and Q2:**
- **Complete:** `python ai_companion_llm_analysis.py`
- **Q2 Demo:** `cd Q2_Automation_PoC && python demo_q2_automation.py`

**Note:** This is a code-only repository. Data files and results are generated at runtime and excluded from version control.


## Technical Details

**LLM Provider:** OpenRouter (free models)
**Model:** `inclusionai/ling-2.6-1t:free`
**Cost:** $0.00 (completely free)
**Dependencies:** See `requirements.txt`
