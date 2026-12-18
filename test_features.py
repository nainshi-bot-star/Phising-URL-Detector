
from ml_features import extract_features
import math

# Test URLs
test_urls = [
    "https://www.google.com",
    "http://secure-login.example.com/verify?account=12345",
    "http://192.168.1.1/login"
]

for url in test_urls:

    print("\nTesting URL:", url)

    features = extract_features(url)

    print("Extracted Features:", features)
    print("Number of Features:", len(features))

    # Check whether all features are numeric
    assert all(isinstance(x, (int, float)) for x in features)

    # Check for invalid numeric values
    assert all(math.isfinite(x) for x in features)

    # We expect 21 features
    assert len(features) == 20

    print("Status: PASSED")

print("\nAll feature extraction tests completed successfully!")
