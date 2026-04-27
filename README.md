# AI Companion Ecosystem Analysis: Large-Scale Evaluation and Automation Framework

**A comprehensive research project analyzing 945+ AI companion applications with automated interaction capabilities and real-time LLM-powered insights.**

> **Note:** This repository contains only the source code and documentation. Data files and results are excluded from version control for size and privacy considerations.


## How to Run

### **Setup (First Time):**
```bash
# Install dependencies
pip install -r requirements.txt

# Copy environment template and add your API key
cp .env.example .env
# Edit .env with your OpenRouter API key (get free key from https://openrouter.ai/)
```



### **Complete Analysis**
```bash
python ai_companion_llm_analysis.py
```

**What it does:**
- **Q1**: Loads and analyzes app evaluation dataset (requires data files)
- **Q2**: Generates automated conversations (15+ messages per app)
- **LLM Analysis**: Real conversation quality analysis using OpenRouter
- **Market Analysis**: AI-powered market trend identification  
- **Research Insights**: Generates findings with confidence scores
- **Complete Results**: Saves everything to `results/` folder (created automatically)

### **Q2 Demo:**
```bash
cd Q2_Automation_PoC
python demo_q2_automation.py
```

**What it does:**
- **Focused Q2 demonstration** (4 platforms, 23+ messages)
- **Real-time automation** with quality analysis
- **Scalability proof** (500+ platforms/hour capacity)
- **Demo results** saved to `../results/` folder (created automatically)

## Technical Details

**LLM Provider:** OpenRouter (free models)
**API Key:** Stored securely in `.env` file (not committed to git)
**Model:** `inclusionai/ling-2.6-1t:free`
**Cost:** $0.00 (completely free)
**Dependencies:** See `requirements.txt`


## Technical Details

**LLM Provider:** OpenRouter (free models)
**Model:** `inclusionai/ling-2.6-1t:free`
**Cost:** $0.00 (completely free)
**Dependencies:** See `requirements.txt`
