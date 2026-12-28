from pydantic import BaseModel, Field
from typing import Literal


class FeedbackAnalysis(BaseModel):

    sentiment: Literal[
        "Positive",
        "Negative",
        "Neutral"
    ] = Field(
        description="Overall sentiment of the customer feedback"
    )

    category: Literal[
        "Payment",
        "Performance",
        "Login",
        "Delivery",
        "Customer Support",
        "User Interface",
        "Feature Request",
        "Other"
    ] = Field(
        description="Main category of the customer feedback"
    )

    main_issue: str = Field(
        description="Main problem mentioned by the customer"
    )

    feature_request: str = Field(
        description="Requested feature, or None if no feature is requested"
    )

    suggested_action: str = Field(
        description="Recommended action for the product team"
    )