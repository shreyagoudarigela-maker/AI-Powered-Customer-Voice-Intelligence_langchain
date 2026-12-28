
from modules.llm import get_llm

from prompts.prompt_templates import (
    issue_detection_prompt,
    feature_extraction_prompt,
    recommendation_prompt,
    summary_prompt
)

llm = get_llm()

feedback_list = """
1. Payment fails frequently during checkout.
2. The application takes too long to load.
3. Please add dark mode.
4. Payment gets stuck when placing orders.
5. Customer support takes too long to respond.
6. I would like to have multiple payment options.
"""

# 1. Test issue detection
issue_messages = issue_detection_prompt.format_messages(
    feedback_list=feedback_list
)

issue_response = llm.invoke(issue_messages)

print("\n--- RECURRING ISSUES ---")
print(issue_response.content)


# 2. Test feature extraction
feature_messages = feature_extraction_prompt.format_messages(
    feedback_list=feedback_list
)

feature_response = llm.invoke(feature_messages)

print("\n--- FEATURE REQUESTS ---")
print(feature_response.content)


# 3. Test product recommendations
analysis = f"""
Recurring Issues:
{issue_response.content}

Feature Requests:
{feature_response.content}
"""

recommendation_messages = recommendation_prompt.format_messages(
    analysis=analysis
)

recommendation_response = llm.invoke(recommendation_messages)

print("\n--- PRODUCT RECOMMENDATIONS ---")
print(recommendation_response.content)


# 4. Test management summary
summary_messages = summary_prompt.format_messages(
    analysis=analysis
)

summary_response = llm.invoke(summary_messages)

print("\n--- MANAGEMENT SUMMARY ---")
print(summary_response.content)
