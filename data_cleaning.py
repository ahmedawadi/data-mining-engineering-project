import pandas as pd

# Load dataset
df = pd.read_csv("./data/amazon_reviews.csv")

# Step 1: Drop old 'price' column if 'product_price' is the one to keep
# df.drop(columns=["price"], inplace=True)

# # Step 2: Fill missing product_price with -1 (or estimate later)
# df["product_price"] = df["product_price"].fillna(-1)

# Step 3: Replace 'undefined' with 'other' to make sure that it doesn't affect the model accuracy
df.replace("undefined", "other", inplace=True)

# deletion of empty reviews rows bc there's no data to train on
df = df.dropna(subset=["review"])

# Step 4: Report cleaned null/undefined status
print("\n✅ Cleaned Data Summary:")
print(df.isnull().sum())
print(df.isna().sum())
print("\n🔍 'unknown' value count per column:")
print((df == "unknown").sum())

print(df.isna().sum())
# Step 5: Save cleaned file
df.to_csv("./data/amazon_reviews_cleanned_data.csv", index=False)
print("\n📁 Saved cleaned dataset as ecommerce_reviews_enhanced_cleaned.csv")
