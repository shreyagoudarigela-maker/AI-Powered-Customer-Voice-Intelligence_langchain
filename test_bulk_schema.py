
from schemas.bulk_schema import (
    IssueGroup,
    FeatureRequest,
    ProductRecommendation
)

# 1. Test recurring issue schema
issue = IssueGroup(
    issue_name="Payment Failure",
    description="Customers experience payment failures during checkout.",
    customer_impact="Customers may be unable to complete their orders.",
    evidence=[
        "Payment fails during checkout.",
        "Payment gets stuck when placing orders."
    ]
)

# 2. Test feature request schema
feature = FeatureRequest(
    feature_name="Dark Mode",
    reason="Customers want a comfortable viewing experience.",
    evidence=[
        "Please add dark mode."
    ]
)

# 3. Test product recommendation schema
recommendation = ProductRecommendation(
    recommendation="Improve payment processing.",
    reason="Multiple reviews mention payment failures.",
    priority="High",
    supporting_evidence=[
        "Payment fails during checkout.",
        "Payment gets stuck when placing orders."
    ]
)

# 4. Display results
print("\n--- ISSUE GROUP ---")
print(issue)

print("\n--- FEATURE REQUEST ---")
print(feature)

print("\n--- PRODUCT RECOMMENDATION ---")
print(recommendation)

print("\nAll bulk schemas are working successfully!")
