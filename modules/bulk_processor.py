
from modules.data_processor import (
    load_feedback_file,
    clean_feedback_data,
    extract_reviews
)

from modules.bulk_analyzer import analyze_bulk_feedback


def process_bulk_feedback(uploaded_file):

    # 1. Load the uploaded file
    df = load_feedback_file(uploaded_file)

    # 2. Clean customer feedback
    cleaned_df = clean_feedback_data(
        df,
        review_column="review"
    )

    # 3. Extract customer reviews
    reviews = extract_reviews(cleaned_df)

    # 4. Convert reviews into text
    feedback_text = "\n".join(
        f"{index + 1}. {review}"
        for index, review in enumerate(reviews)
    )

    # 5. Analyze feedback using the LLM
    analysis_result = analyze_bulk_feedback(
        feedback_text
    )

    # 6. Return cleaned data and analysis
    return cleaned_df, analysis_result
