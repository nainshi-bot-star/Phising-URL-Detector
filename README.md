# Phishing URL Detector (PhishGuard)

A Flask-based educational phishing URL detector combining URL heuristic checks and a trained machine-learning model.

## Project files

- `app.py` — Flask web application.
- `detector.py` — URL validation and heuristic risk scoring.
- `ml_features.py` — extracts URL features for the ML model.
- `ml_predictor.py` — loads `phishing_model.joblib` and predicts a URL label.
- `phishing_model.joblib` — trained model required by the application.
- `database.py` — creates and accesses the local SQLite scan-history database.
- `PhiUSIIL_Phishing_URL_Dataset.csv.gz` — compressed dataset archive. Keep the `.gz` extension; pandas can read it directly when compression is inferred.
- `check_columns.py`, `inspect_dataset.py` — dataset inspection utilities.
- `test_features.py`, `test_ml_predictor.py` — basic test scripts.

## Setup

1. Install Python 3.9 or later.
2. Create and activate a virtual environment (recommended).
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the app:

   ```bash
   python app.py
   ```

5. Open `http://127.0.0.1:5000` in your browser.

The SQLite database (`phishguard.db`) is created locally when the app starts. It is intentionally excluded from Git because it may contain browsing/scan history.

## Dataset notes

The original CSV was compressed with gzip without removing rows or changing the dataset contents. The dataset inspection scripts use the compressed `.csv.gz` file.

## Disclaimer

This is an educational prototype. A low risk score or a “Legitimate” prediction does not guarantee that a URL is safe.
