
from schemas.bulk_schema import (
    BulkAnalysisResult,
    IssueGroup,
    FeatureRequest,
    ProductRecommendation
)

result = BulkAnalysisResult(

    recurring_issues=[
        IssueGroup(
            issue_name="Payment Failure",
            description="Payments fail during checkout.",
            customer_impact="Customers cannot complete orders.",
            evidence=["Payment fails during checkout."]
        ),
        IssueGroup(
            issue_name="Slow Performance",
            description="The application takes too long to load.",
            customer_impact="Customers experience delays.",
            evidence=["The app is very slow."]
        )
    ],

    feature_requests=[
        FeatureRequest(
            feature_name="Dark Mode",
            reason="Customers want a comfortable viewing experience.",
            evidence=["Please add dark mode."]
        )
    ],

    recommendations=[
        ProductRecommendation(
            recommendation="Improve payment processing.",
            reason="Customers report repeated payment failures.",
            priority="High",
            supporting_evidence=["Payment fails during checkout."]
        )
    ]
)

print("\n--- COMPLETE BULK ANALYSIS ---")
print(result.model_dump_json(indent=4))

print("\nBulk analysis result schema is working!")
