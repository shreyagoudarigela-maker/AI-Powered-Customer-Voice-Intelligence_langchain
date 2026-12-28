
import pandas as pd

from modules.data_processor import load_feedback_file


# 1. Create sample customer feedback data
data = {
    "customer_id": [101, 102, 103, 104, 105],
    "review": [
        "Payment fails during checkout.",
        "The application is very slow.",
        "Please add dark mode.",
        "Customer support is not responding.",
        "I want multiple payment options."
    ],
    "product_version": [
        "1.0", "1.0", "1.1", "1.1", "1.2"
    ]
}

df = pd.DataFrame(data)


# 2. Create sample CSV and Excel files
df.to_csv("sample_feedback.csv", index=False)
df.to_excel("sample_feedback.xlsx", index=False)


# 3. Test CSV processing
with open("sample_feedback.csv", "rb") as file:
    csv_result = load_feedback_file(file)

print("\n--- CSV FILE RESULT ---")
print(csv_result)


# 4. Test Excel processing
with open("sample_feedback.xlsx", "rb") as file:
    excel_result = load_feedback_file(file)

print("\n--- EXCEL FILE RESULT ---")
print(excel_result)


print("\nBoth CSV and Excel files processed successfully!")
