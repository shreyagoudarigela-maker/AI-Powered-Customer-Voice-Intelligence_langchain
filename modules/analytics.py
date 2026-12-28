
import pandas as pd


def get_issue_chart_data(results):

    data = []

    for issue in results.recurring_issues:
        data.append({
            "Issue": issue.issue_name,
            "Customer Feedback Count": len(issue.evidence)
        })

    return pd.DataFrame(data)


def get_recommendation_priority_data(results):

    priorities = [
        recommendation.priority.capitalize()
        for recommendation in results.recommendations
    ]

    priority_counts = pd.Series(priorities).value_counts()

    return priority_counts.rename_axis(
        "Priority"
    ).reset_index(name="Recommendations")


def get_version_chart_data(comparison_df):

    return comparison_df[
        ["Product Version", "Total Reviews", "Recurring Issues"]
    ].copy()
