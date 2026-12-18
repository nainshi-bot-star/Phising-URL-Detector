
import csv
import gzip
from collections import Counter

filename = "PhiUSIIL_Phishing_URL_Dataset.csv.gz"

label_counts = Counter()
examples = {}

with gzip.open(filename, "rt", encoding="utf-8-sig", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        label = row["label"].strip()
        label_counts[label] += 1

        if label not in examples:
            examples[label] = row["URL"]

print("\nLABEL COUNTS:")
for label, count in label_counts.items():
    print(f"Label {label}: {count} URLs")

print("\nEXAMPLE URL FOR EACH LABEL:")
for label, url in examples.items():
    print(f"Label {label}: {url}")
