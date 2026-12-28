from modules.bulk_analyzer import analyze_bulk_feedback
from modules.summary_generator import generate_management_summary

feedback_list = """
1. Payment fails during checkout.
2. The application is very slow.
3. Please add dark mode.
4. Customer support is not responding.
5. I want multiple payment options.
"""

analysis = analyze_bulk_feedback(feedback_list)

summary = generate_management_summary(analysis)

print("\nMANAGEMENT SUMMARY")
print("=" * 50)
print(summary)