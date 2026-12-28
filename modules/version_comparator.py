
import pandas as pd


def group_feedback_by_version(df):

    # Check required columns
    required_columns = ["review", "product_version"]

    for column in required_columns:
        if column not in df.columns:
            raise ValueError(
                f"Required column '{column}' not found."
            )

    # Remove rows with missing version information
    version_df = df.dropna(
        subset=["product_version"]
    ).copy()

    # Group reviews by product version
    version_feedback = {}

    for version, group in version_df.groupby(
        "product_version",
        sort=False
    ):

        reviews = group["review"].tolist()

        version_feedback[str(version)] = reviews

    return version_feedback

from modules.bulk_analyzer import analyze_bulk_feedback


def analyze_version_feedback(df):

    # 1. Group feedback by product version
    version_feedback = group_feedback_by_version(df)

    version_analysis = {}

    # 2. Analyze each version separately
    for version, reviews in version_feedback.items():

        # Convert reviews into text
        feedback_text = "\n".join(
            f"{index + 1}. {review}"
            for index, review in enumerate(reviews)
        )

        # 3. Generate LLM analysis
        result = analyze_bulk_feedback(feedback_text)

        # 4. Store analysis for each version
        version_analysis[version] = result

    return version_analysis
import pandas as pd

def create_version_comparison_table(df, version_analysis):
    version_feedback = group_feedback_by_version(df)

    comparison_data = []

    for version, result in version_analysis.items():
        high_priority = sum(
            1 for recommendation in result.recommendations
            if recommendation.priority.lower() == "high"
        )

        comparison_data.append({
            "Product Version": version,
            "Total Reviews": len(version_feedback[version]),
            "Recurring Issues": len(result.recurring_issues),
            "Feature Requests": len(result.feature_requests),
            "Total Recommendations": len(result.recommendations),
            "High Priority Recommendations": high_priority
        })

    return pd.DataFrame(comparison_data)