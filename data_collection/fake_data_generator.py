import pandas as pd
import numpy as np
import random
from faker import Faker

fake = Faker()

# Configuration
np.random.seed(42)
random.seed(42)
N_ROWS = 10000

# Product categories with names and price ranges
products = {
    "electronics": {
        "items": [
            "Wireless Earbuds",
            "Smart Watch",
            "Bluetooth Speaker",
            "Phone Case",
            "Tablet Stand",
        ],
        "price_range": (15, 300),
    },
    "clothing": {
        "items": [
            "Cotton T-Shirt",
            "Denim Jeans",
            "Winter Jacket",
            "Running Shoes",
            "Silk Scarf",
        ],
        "price_range": (10, 200),
    },
    "home": {
        "items": ["Coffee Maker", "Air Fryer", "Throw Pillow", "Desk Lamp", "Yoga Mat"],
        "price_range": (20, 250),
    },
    "beauty": {
        "items": ["Lipstick", "Face Cream", "Hair Dryer", "Perfume", "Sunscreen"],
        "price_range": (5, 150),
    },
}

# US states for customer locations
states = [
    "AL",
    "AK",
    "AZ",
    "AR",
    "CA",
    "CO",
    "CT",
    "DE",
    "FL",
    "GA",
    "HI",
    "ID",
    "IL",
    "IN",
    "IA",
    "KS",
    "KY",
    "LA",
    "ME",
    "MD",
    "MA",
    "MI",
    "MN",
    "MS",
    "MO",
    "MT",
    "NE",
    "NV",
    "NH",
    "NJ",
    "NM",
    "NY",
    "NC",
    "ND",
    "OH",
    "OK",
    "OR",
    "PA",
    "RI",
    "SC",
    "SD",
    "TN",
    "TX",
    "UT",
    "VT",
    "VA",
    "WA",
    "WV",
    "WI",
    "WY",
]

# Review templates with placeholders
positive_templates = [
    "Love my new {product}! {positive_comment}",
    "Perfect {product}! {positive_comment} Worth every penny of ${price}.",
    "Exceeded expectations. {positive_comment}",
    "10/10 would recommend {product}. {positive_comment}",
    "Amazing quality for the price. {positive_comment}",
]

neutral_templates = [
    "The {product} is okay for ${price}. {neutral_comment}",
    "Received {product} as described. {neutral_comment}",
    "It's a decent {product}. {neutral_comment}",
    "Does what it's supposed to. {neutral_comment}",
    "Average experience with {product}. {neutral_comment}",
]

negative_templates = [
    "Disappointed with {product}. {negative_comment} Not worth ${price}.",
    "Would not buy {product} again. {negative_comment}",
    "Terrible experience! {negative_comment}",
    "Defective {product}! {negative_comment}",
    "Worst purchase ever. {negative_comment} Waste of ${price}.",
]

# Comment components
positive_comments = [
    "Works perfectly and looks great.",
    "Shipping was faster than expected to {location}.",
    "Customer service was very helpful when I had questions.",
    "Packaging was secure and eco-friendly.",
    "Exactly what I was looking for.",
]

neutral_comments = [
    "Delivery took about a week to {location}.",
    "Product looks like the photos.",
    "Haven't had any issues so far.",
    "It's fine for the price.",
    "Nothing special but gets the job done.",
]

negative_comments = {
    "product_quality": [
        "Arrived damaged with scratches.",
        "Stopped working after 2 days.",
        "Material feels cheap and flimsy.",
        "Wrong color/item was sent.",
        "Missing parts as described.",
    ],
    "customer_service": [
        "Waited 3 weeks for a refund.",
        "Representative was rude on the phone.",
        "No response to my emails about the issue.",
        "They refused to honor the warranty.",
        "Still haven't received my return label.",
    ],
    "shipping": [
        "Package was lost for 3 weeks.",
        "Arrived 2 weeks later than promised.",
        "Item was left in the rain at my {location} home.",
        "Delivery person never rang my doorbell.",
        "Box was crushed during shipping.",
    ],
    "pricing": [
        "Charged ${price} but website showed lower price.",
        "Not worth half the price I paid.",
        "Found the same item cheaper elsewhere.",
        "Hidden fees at checkout.",
        "Price dropped by 30% right after I bought it.",
    ],
}


def generate_review():
    # Randomly select product category and item
    category = random.choice(list(products.keys()))
    product = random.choice(products[category]["items"])
    price = round(random.uniform(*products[category]["price_range"]), 2)
    location = random.choice(states)

    # Determine sentiment and issue type with better balance
    sentiment, issue_type = random.choices(
        [
            ("positive", "none"),
            ("neutral", "none"),
            ("negative", "product_quality"),
            ("negative", "customer_service"),
            ("negative", "shipping"),
            ("negative", "pricing"),
        ],
        weights=[0.4, 0.2, 0.15, 0.1, 0.1, 0.05],  # Reduced "none" frequency
        k=1,
    )[0]

    # Generate review text
    if sentiment == "positive":
        template = random.choice(positive_templates)
        review = template.format(
            product=product,
            positive_comment=random.choice(positive_comments).format(location=location),
            price=price,
        )
    elif sentiment == "neutral":
        template = random.choice(neutral_templates)
        review = template.format(
            product=product,
            neutral_comment=random.choice(neutral_comments).format(location=location),
            price=price,
        )
    else:  # negative
        template = random.choice(negative_templates)
        review = template.format(
            product=product,
            negative_comment=random.choice(negative_comments[issue_type]).format(
                location=location, price=price
            ),
            price=price,
        )

    return {
        "review": review,
        "sentiment": sentiment,
        "issue_type": issue_type,
        "product_category": category,
        "product_name": product,
        "price": price,
        "customer_location": location,
    }


# Generate DataFrame
data = [generate_review() for _ in range(N_ROWS)]
df = pd.DataFrame(data)

# Verify issue_type distribution
print("Issue Type Distribution:")
print(df["issue_type"].value_counts(normalize=True))

# Save to CSV
df.to_csv("ecommerce_reviews_enhanced.csv", index=False)
print("\nGenerated 10,000 rows of enhanced review data!")
