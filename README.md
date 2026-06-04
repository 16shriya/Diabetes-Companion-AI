# Diabetes Companion AI

Diabetes Companion AI is an explainable healthcare web application that predicts diabetes risk, explains the prediction using SHAP, and provides actionable counterfactual recommendations to help users understand how lifestyle-related changes may reduce their future risk.

## Features

- Diabetes risk prediction using CatBoost
- Explainable AI using SHAP
- Patient-level risk explanations
- Counterfactual risk reduction recommendations
- AI-powered health insights using OpenRouter/AIPipe
- Flask-based web application

## Tech Stack

- Python
- Flask
- CatBoost
- SHAP
- Pandas
- Scikit-learn
- OpenRouter / AIPipe API

## Project Structure

```text
DiabetesCompanionAI/
│
├── flask_app/
├── models/
├── explainability/
├── counterfactual/
├── ai/
├── templates/
├── static/
└── notebook/
```

## Installation

```bash
git clone <repo-url>
cd DiabetesCompanionAI

pip install -r requirements.txt
```

## Run Application

```bash
python app.py
```

Open:

```text
http://127.0.0.1:5000
```

## Disclaimer

This project is intended for educational and research purposes only and should not be used as a substitute for professional medical advice, diagnosis, or treatment.

## Future Roadmap

- NHANES-based model
- Male and female support
- Future health simulation engine
- Personalized AI health coaching
- Voice-enabled companion using Murf AI

```

```
