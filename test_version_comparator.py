
import pandas as pd

from modules.version_comparator import (
    group_feedback_by_version
)


# 1. Create sample customer feedback
data = {
    "customer_id": [101, 102, 103, 104, 105, 106],

    "review": [
        "Payment fails during checkout.",
        "The application is very slow.",
        "Please add dark mode.",
        "Payment gets stuck when placing orders.",
        "Customer support is slow.",
        "I want multiple payment options."
    ],

    "product_version": [
        "1.0", "1.0", "1.1",
        "1.1", "1.2", "1.2"
    ]
}

df = pd.DataFrame(data)


# 2. Group feedback by product version
version_feedback = group_feedback_by_version(df)


# 3. Display grouped reviews
print("\n--- CUSTOMER FEEDBACK BY PRODUCT VERSION ---")

for version, reviews in version_feedback.items():

    print(f"\nProduct Version: {version}")

    for review in reviews:
        print("-", review)


# 4. Display review counts
print("\n--- VERSION-WISE REVIEW COUNTS ---")

for version, reviews in version_feedback.items():

    print(f"Version {version}: {len(reviews)} reviews")


print("\nProduct version grouping successful!")
