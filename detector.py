import ipaddress
from urllib.parse import urlparse


SUSPICIOUS_KEYWORDS = [
    "verify-account",
    "login-secure",
    "password-reset",
    "account-confirmation",
    "update-payment",
]

SHORTENER_DOMAINS = {
    "bit.ly",
    "tinyurl.com",
    "t.co",
    "is.gd",
}


def analyze_url(url):
    url = url.strip()

    # Step 1: Check for empty or excessively long input.
    if not url or len(url) > 2048:
        return {
            "valid": False,
            "risk_score": 0,
            "risk_level": "Invalid",
            "findings": ["URL is empty or too long."],
        }

    # Step 2: Parse the URL.
    candidate = url if "://" in url else "https://" + url

    try:
        parsed = urlparse(candidate)
        hostname = parsed.hostname

        if (
            parsed.scheme not in ("http", "https")
            or not hostname
            or any(char.isspace() for char in candidate)
        ):
            raise ValueError("Invalid URL")

        # Validate the port if one is present.
        _ = parsed.port

    except (ValueError, UnicodeError):
        return {
            "valid": False,
            "risk_score": 0,
            "risk_level": "Invalid",
            "findings": ["The URL format is invalid."],
        }

    # Step 3: Initialize the score and findings.
    score = 0
    findings = []

    # Step 4: Check whether HTTPS is used.
    if parsed.scheme != "https":
        score += 15
        findings.append("The URL does not use HTTPS.")

    # Step 5: Check whether the hostname is an IP address.
    try:
        ipaddress.ip_address(hostname)
        score += 25
        findings.append("The hostname is an IP address.")
    except ValueError:
        pass

    # Step 6: Check for an @ symbol in the URL authority.
    if "@" in parsed.netloc:
        score += 20
        findings.append("The URL authority contains an @ symbol.")

    # Step 7: Check the URL length.
    if len(url) > 100:
        score += 10
        findings.append("The URL is unusually long.")

    # Step 8: Check for known link-shortening domains.
    if hostname.lower() in SHORTENER_DOMAINS:
        score += 15
        findings.append("The hostname uses a known link-shortening service.")

    # Step 9: Check for selected suspicious-looking keywords.
    matched_keywords = [
        keyword
        for keyword in SUSPICIOUS_KEYWORDS
        if keyword in candidate.lower()
    ]

    if matched_keywords:
        score += min(20, 10 * len(matched_keywords))
        findings.append(
            "Suspicious-looking keywords found: "
            + ", ".join(matched_keywords)
        )

    # Step 10: Cap the score at 100.
    score = min(score, 100)

    # Step 11: Assign a preliminary risk category.
    if score >= 50:
        risk_level = "High"
    elif score >= 25:
        risk_level = "Medium"
    else:
        risk_level = "Low"

    if not findings:
        findings.append("No configured warning indicators were detected.")

    return {
        "valid": True,
        "risk_score": score,
        "risk_level": risk_level,
        "findings": findings,
    }
