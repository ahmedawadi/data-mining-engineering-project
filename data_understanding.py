import pandas as pd

# Load the CSV
df = pd.read_csv("./data/amazon_reviews.csv")

# Show general info and null counts
print("🧾 General Null Count (NaN, empty cells):")
print(df.isna().sum())
print()

# Check for literal 'undefined' strings per column
print("🔍 'undefined' values count per column:")
undefined_counts = (df == "undefined").sum()
print(undefined_counts)
print()

# Optional: Show rows with empty or 'undefined' values
print("📌 Rows with empty (NaN) or 'undefined' values:")
problem_rows = df[df.isna().any(axis=1) | (df == "undefined").any(axis=1)]
print(problem_rows)
