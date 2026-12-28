
import pandas as pd

from modules.data_processor import (
    clean_feedback_data,
    extract_reviews
)


# 1. Create sample customer feedback
data = {
    "customer_id": [101, 102, 103, 104, 105, 106],
    "review": [
        "Payment fails during checkout.",
        None,
        "   ",
        "The application is very slow.",
        "Please add dark mode.",
        ""
    ],
    "product_version": [
        "1.0", "1.0", "1.1", "1.1", "1.2", "1.2"
    ]
}

df = pd.DataFrame(data)


# 2. Clean customer feedback
cleaned_df = clean_feedback_data(df)


# 3. Extract valid reviews
reviews = extract_reviews(cleaned_df)


# 4. Display results
print("\n--- ORIGINAL DATASET ---")
print(df)

print("\n--- CLEANED DATASET ---")
print(cleaned_df)

print("\n--- EXTRACTED CUSTOMER REVIEWS ---")

for review in reviews:
    print("-", review)

print("\nOriginal review count:", len(df))
print("Valid review count:", len(reviews))
print("Removed review count:", len(df) - len(reviews))
