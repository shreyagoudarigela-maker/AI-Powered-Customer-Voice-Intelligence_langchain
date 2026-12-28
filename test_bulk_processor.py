
from modules.bulk_processor import process_bulk_feedback


# 1. Open the sample CSV file
with open("sample_feedback.csv", "rb") as file:

    # 2. Process customer feedback
    cleaned_df, result = process_bulk_feedback(file)


# 3. Display dataset information
print("\n--- DATASET INFORMATION ---")

print("Total valid reviews:", len(cleaned_df))

print("\nCleaned customer feedback:")
print(cleaned_df)


# 4. Display recurring issues
print("\n--- RECURRING ISSUES ---")

for issue in result.recurring_issues:
    print("-", issue.issue_name)


# 5. Display feature requests
print("\n--- FEATURE REQUESTS ---")

for feature in result.feature_requests:
    print("-", feature.feature_name)


# 6. Display product recommendations
print("\n--- PRODUCT RECOMMENDATIONS ---")

for recommendation in result.recommendations:
    print("\nRecommendation:", recommendation.recommendation)
    print("Priority:", recommendation.priority)


print("\nComplete CSV-to-LLM workflow successful!")
