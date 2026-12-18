
from ml_predictor import predict_url

test_urls = [
    "https://www.google.com",
    "http://secure-login.example.com/verify?account=12345",
    "http://192.168.1.1/login",
    "https://www.wikipedia.org"
]

print("\nPHISHGUARD - ML MODEL TEST")
print("=" * 40)

for url in test_urls:

    print("\nTesting URL:", url)

    result = predict_url(url)

    print("Prediction:", result["prediction"])
    print("Confidence:", str(result["confidence"]) + "%")

    print("-" * 40)

print("\nML MODEL TEST COMPLETED!")
