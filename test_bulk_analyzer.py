
from modules.bulk_analyzer import analyze_bulk_feedback


# 1. Sample customer reviews
feedback_list = """
1. Payment fails frequently during checkout.
2. The application takes too long to load.
3. Please add dark mode.
4. Payment gets stuck when placing orders.
5. Customer support takes too long to respond.
6. I would like to have multiple payment options.
7. The app crashes when I try to complete my payment.
"""


# 2. Analyze bulk feedback
result = analyze_bulk_feedback(feedback_list)


# 3. Display recurring issues
print("\n--- RECURRING CUSTOMER ISSUES ---")

for issue in result.recurring_issues:
    print("\nIssue:", issue.issue_name)
    print("Description:", issue.description)
    print("Customer Impact:", issue.customer_impact)
    print("Evidence:", issue.evidence)


# 4. Display feature requests
print("\n--- FEATURE REQUESTS ---")

for feature in result.feature_requests:
    print("\nFeature:", feature.feature_name)
    print("Reason:", feature.reason)
    print("Evidence:", feature.evidence)


# 5. Display product recommendations
print("\n--- PRODUCT RECOMMENDATIONS ---")

for recommendation in result.recommendations:
    print("\nRecommendation:", recommendation.recommendation)
    print("Reason:", recommendation.reason)
    print("Priority:", recommendation.priority)
    print("Evidence:", recommendation.supporting_evidence)
