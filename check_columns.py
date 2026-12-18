
import pandas as pd

filename = "PhiUSIIL_Phishing_URL_Dataset.csv.gz"

# Read only the first 5 rows to save RAM
df = pd.read_csv(filename, nrows=5)

print("\nDATASET COLUMN NAMES:")
print(df.columns.tolist())

print("\nTOTAL NUMBER OF COLUMNS:")
print(len(df.columns))

print("\nFIRST 5 RECORDS:")
print(df.head())

print("\nDATA TYPES:")
print(df.dtypes)
