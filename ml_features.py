
import re
import math
import ipaddress
from urllib.parse import urlparse


def extract_features(url):
    url = str(url).strip()
    candidate = url if "://" in url else "http://" + url
    parsed = urlparse(candidate)

    hostname = parsed.hostname or ""
    path = parsed.path
    full_url = url.lower()

    try:
        ipaddress.ip_address(hostname)
        has_ip = 1
    except ValueError:
        has_ip = 0

    features = [
        len(url),
        len(hostname),
        url.count("."),
        url.count("-"),
        url.count("@"),
        url.count("?"),
        url.count("="),
        url.count("/"),
        url.count("//"),
        sum(char.isdigit() for char in url),
        sum(char.isalpha() for char in url),
        int(has_ip),
        int(parsed.scheme == "https"),
        int(len(hostname.split(".")) > 3),
        int("www" in hostname.lower()),
        int(bool(re.search(r"[0-9]", hostname))),
        int(bool(re.search(r"(login|verify|secure|account|update|bank)", full_url))),
        len(path),
        sum(not char.isalnum() for char in url),
        math.log1p(len(url))
    ]

    return features
