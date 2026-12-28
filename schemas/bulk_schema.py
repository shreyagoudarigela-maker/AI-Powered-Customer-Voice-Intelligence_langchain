from pydantic import BaseModel, Field
from typing import List


class IssueGroup(BaseModel):

    issue_name: str = Field(
        description="Name of the recurring customer issue"
    )

    description: str = Field(
        description="Explanation of the issue"
    )

    customer_impact: str = Field(
        description="How this issue affects customers"
    )

    evidence: List[str] = Field(
        description="Customer feedback examples supporting this issue"
    )


class FeatureRequest(BaseModel):

    feature_name: str = Field(
        description="Name of the requested feature"
    )

    reason: str = Field(
        description="Why customers want this feature"
    )

    evidence: List[str] = Field(
        description="Customer feedback supporting this request"
    )


class ProductRecommendation(BaseModel):

    recommendation: str = Field(
        description="Suggested product improvement"
    )

    reason: str = Field(
        description="Why this improvement is recommended"
    )

    priority: str = Field(
        description="Priority level: High, Medium, or Low"
    )

    supporting_evidence: List[str] = Field(
        description="Customer feedback supporting this recommendation"
    )


class BulkAnalysisResult(BaseModel):

    recurring_issues: List[IssueGroup] = Field(
        description="List of recurring customer issues"
    )

    feature_requests: List[FeatureRequest] = Field(
        description="List of requested product features"
    )

    recommendations: List[ProductRecommendation] = Field(
        description="List of evidence-based product recommendations"
    )
