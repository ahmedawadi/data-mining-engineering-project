import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import random

# Configure headers to mimic a browser visit
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9",
}

# Replace with your target Amazon product URL
products = [
    "https://www.amazon.com/Ecshock-15-ProMAX-Phone-Fingerprint/dp/B0DDW466LF/",
    "https://www.amazon.com/ASUS/dp/B0CRDCXRK2",
]

# Find all reviews (up to max_reviews)
products_details = []


def scrape_amazon_reviews(url, max_reviews=20):
    # Fetch the product page
    response = requests.get(url, headers=headers)
    soup = BeautifulSoup(response.text, "html.parser")

    product_details = []

    # Extract product details
    product_name = (
        soup.find(id="productTitle").get_text(strip=True)
        if soup.find(id="productTitle")
        else "undefined"
    )
    product_price = (
        soup.find(class_="a-price-whole").get_text(strip=True)
        if soup.find(class_="a-price-whole")
        else "undefined"
    )

    review_elements = soup.select("div.review-text-content span")[:max_reviews]

    for i, review in enumerate(review_elements, 1):
        product_details.append(
            {
                "review_id": i,
                "review_text": review.get_text(strip=True),
                "product_name": product_name,
                "product_price": product_price,
                "product_category": "undefined",  # As specified
                "customer_location": "undefined",  # As specified
            }
        )
        time.sleep(random.uniform(0.5, 1.5))  # Random delay to avoid blocking

    return product_details


# Run the scraper

for product_url in products:
    product_details = scrape_amazon_reviews(product_url)

    products_details.append(product_details)

flattent_products_details = [y for x in products_details for y in x]

df = pd.DataFrame(flattent_products_details)
df.to_csv("../data/amazon_reviews_20.csv", index=False)
