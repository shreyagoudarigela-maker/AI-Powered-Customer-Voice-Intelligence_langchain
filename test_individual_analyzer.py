
from modules.feedback_analyzer import analyze_feedback


# 1. Provide a customer review
feedback = """
The application is very slow.
My payment fails whenever I place an order.
Please improve the checkout experience.
"""


# 2. Analyze the feedback
result = analyze_feedback(feedback)


# 3. Display the analysis
print("\n--- INDIVIDUAL CUSTOMER FEEDBACK ANALYSIS ---")

print("Sentiment:", result.sentiment)

print("Category:", result.category)

print("Main Issue:", result.main_issue)

print("Feature Request:", result.feature_request)

print("Suggested Action:", result.suggested_action)
