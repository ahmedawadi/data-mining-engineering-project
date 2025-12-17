import pandas as pd
import re

# Load data
df = pd.read_csv("data/amazon_reviews_cleanned_data.csv")

"""
  In the data processing we're going to make all characters lower case to make all words tread like the same words Amazing and amazing are not the same
  we've removed extra spaces
  we've remove numbers and special charchters bc no need for them our objective is about the text
"""


# Define clean-up function
def clean_text(text):
    text = str(text).lower()  # Lowercase
    text = re.sub(r"[^a-z\s]", "", text)  # Remove punctuation, numbers, special chars
    text = re.sub(r"\s+", " ", text)  # Remove extra spaces
    return text.strip()


clean_text("Love my new Bluetooth Speaker! Packaging was secure and eco-friendly.")
# Apply cleaning
df["review"] = df["review"].apply(clean_text)
df = df.dropna(subset=["review"])  # This will remove rows where 'review' is NaN

print(df.isna().sum())


# Save to new file
df.to_csv("data/amazon_reviews_processed_data.csv", index=False)
print("\n✅ Cleaned reviews saved in ecommerce_reviews_cleaned_text.csv")

df = pd.read_csv("./data/amazon_reviews_processed_data.csv")
print(df[df["review"].isna()])
