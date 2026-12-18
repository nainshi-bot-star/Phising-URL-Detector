
import joblib
from ml_features import extract_features

# Load the trained Random Forest model
model = joblib.load("phishing_model.joblib")


def predict_url(url):

    # Extract the same 20 features used during training
    features = extract_features(url)

    # Generate prediction
    prediction = int(model.predict([features])[0])

    # Get prediction probabilities
    probabilities = model.predict_proba([features])[0]

    # Match probabilities with their corresponding labels
    probability_map = dict(zip(model.classes_, probabilities))

    # Dataset labels:
    # 0 = Phishing
    # 1 = Legitimate

    if prediction == 0:
        result = "Phishing"
    else:
        result = "Legitimate"

    confidence = float(probability_map[prediction]) * 100

    return {
        "prediction": result,
        "confidence": round(confidence, 2)
    }
