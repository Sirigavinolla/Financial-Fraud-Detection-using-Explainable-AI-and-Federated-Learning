# Financial Fraud Detection using Explainable AI and Federated Learning

B.Tech major project repository based on the project report supplied for this project.

## Project overview

The report explores financial transaction fraud detection using the PaySim1 dataset, machine-learning models, Explainable AI (SHAP), and a privacy-oriented Federated Learning approach. It documents a Flask web application and a MySQL registration database.

## Technology stack documented

- Python, Flask, MySQL
- Pandas, NumPy, scikit-learn, XGBoost, Joblib
- SHAP for model explainability
- Federated Learning as a privacy-preserving approach

## Repository contents

```text
Financial-Fraud-Detection/
├── README.md
├── requirements.txt
├── schema.sql
├── .env.example
├── .gitignore
├── Procfile
├── docs/
│   └── Project-Report.docx
├── certificates/
│   └── README.md
├── src/
│   └── README.md
├── templates/
│   └── README.md
├── static/
│   ├── css/
│   ├── js/
│   └── images/
├── models/
├── notebooks/
└── screenshots/
```

## Important implementation status

This package is prepared from the project report and the previously available GitHub starter files. The complete original application source folder, HTML template files, trained model (`random_forest_model.joblib`), and a reproducible Federated Learning implementation were not present in the supplied files. Therefore, this repository is a documentation-and-setup package, **not a verified, runnable end-to-end application**.

The report's code chapter contains partial Flask code. It should not be treated as a complete application by itself. Add your actual `app.py`, templates, training scripts, and model file if you have them, then test the project before describing it as runnable.

## Setup notes

1. Install Python 3.10 or later and MySQL.
2. Create a virtual environment:
   ```bash
   python -m venv .venv
   ```
3. Activate it on Windows:
   ```bash
   .venv\\Scripts\\activate
   ```
   On macOS/Linux:
   ```bash
   source .venv/bin/activate
   ```
4. Install the documented dependencies:
   ```bash
   pip install -r requirements.txt
   ```
5. Create the database and users table using `schema.sql`.
6. Copy `.env.example` to `.env` and enter your own local database credentials and a strong Flask secret key. Never commit `.env`.
7. Add the missing original application files before trying to run or deploy the web application.

## Dataset and model files

The report identifies PaySim1 as the dataset. Check the dataset's licence/terms before sharing it. Do not upload private transaction data. Add a trained model only if you have the actual model file and permission to distribute it.

## Security checklist

- Keep passwords, API keys, database credentials, and `.env` out of GitHub.
- Store password hashes, never plain-text passwords.
- Use a strong secret key from environment variables.
- Disable Flask debug mode in production.
- Validate uploaded files and restrict file size/type before processing.

## Certificates

IRJET Certificate 

## Contributors

- Kandukuri Sai Sruthi
- G Shirisha
- K Nikhil

B.Tech, Computer Science and Engineering (2022–2026)

## Disclaimer

Academic project for learning and demonstration. This package does not establish production readiness and must not be used to make real financial-security decisions.
