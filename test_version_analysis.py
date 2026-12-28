
import pandas as pd

from modules.version_comparator import analyze_version_feedback
from modules.version_comparator import create_version_comparison_table

# 1. Create sample dataset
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


# 2. Analyze feedback by version
results = analyze_version_feedback(df)


# 3. Display version-wise insights
for version, result in results.items():

    print(f"\n{'=' * 50}")
    print(f"PRODUCT VERSION: {version}")
    print(f"{'=' * 50}")

    print("\nRecurring Issues:")

    for issue in result.recurring_issues:
        print("-", issue.issue_name)

    print("\nFeature Requests:")

    for feature in result.feature_requests:
        print("-", feature.feature_name)

    print("\nRecommendations:")

    for recommendation in result.recommendations:
        print("-", recommendation.recommendation)
        print("  Priority:", recommendation.priority)


print("\nVersion-wise LLM analysis completed!")
comparison_df = create_version_comparison_table(df, results)

print("\nPRODUCT VERSION COMPARISON")
print(comparison_df.to_string(index=False))