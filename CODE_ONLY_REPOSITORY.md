# Code-Only Repository Structure

This repository contains only the essential source code and documentation for the AI Companion Ecosystem Analysis project.

## 📁 What's Included

```
├── Q2_Automation_PoC/
│   ├── Q2_AUTOMATION_SUBMISSION.md      # Complete Q2 submission document
│   └── demo_q2_automation.py            # Q2 demo script
├── .env.example                        # Environment template
├── .gitignore                          # Git ignore rules
├── requirements.txt                    # Python dependencies
├── ai_companion_llm_analysis.py        # Main analysis script
├── README.md                           # Setup and usage instructions
└── CODE_ONLY_REPOSITORY.md            # This file
```

## 🚫 What's Excluded (via .gitignore)

- `files/` - Original app store data files (7.6MB)
- `Q1_App_Evaluation/` - Evaluation datasets and results
- `results/` - Generated analysis outputs
- `*.json` - All JSON data files
- `*.csv` - All CSV data files
- `.env` - Environment variables with API keys

## 🎯 Benefits of Code-Only Approach

1. **Lightweight Repository** - Only essential code files
2. **Security** - No sensitive data or API keys committed
3. **Flexibility** - Users provide their own data
4. **Clean History** - No large binary files in git history
5. **Fast Cloning** - Minimal repository size

## 🚀 To Use This Repository

1. Clone the repository
2. Install dependencies: `pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and add your OpenRouter API key
4. Provide your own data files in the expected structure (see README.md)
5. Run the analysis scripts

## 📊 Expected Data Structure (Not Included)

Users need to provide:
```
files/
├── app_store_apps_details.json      # iOS app data
└── google_play_apps_details.json   # Android app data

Q1_App_Evaluation/
├── ai_companion_apps_evaluation.csv # Evaluation results
└── ai_companion_evaluation_sample.csv # Sample evaluation
```

The scripts will create `results/` folder automatically when run.