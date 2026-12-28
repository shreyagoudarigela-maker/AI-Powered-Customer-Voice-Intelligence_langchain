
import pandas as pd


# 1. Load customer feedback file
def load_feedback_file(uploaded_file):

    file_name = uploaded_file.name.lower()

    if file_name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)

    elif file_name.endswith(".xlsx"):
        df = pd.read_excel(uploaded_file)

    else:
        raise ValueError(
            "Unsupported file format. Upload CSV or XLSX."
        )

    if df.empty:
        raise ValueError("The uploaded file is empty.")

    return df


# 2. Validate and clean customer feedback
def clean_feedback_data(df, review_column="review"):

    # Check whether the review column exists
    if review_column not in df.columns:
        raise ValueError(
            f"Required column '{review_column}' not found."
        )

    # Remove missing reviews
    df = df.dropna(subset=[review_column]).copy()

    # Convert reviews to strings and remove extra spaces
    df[review_column] = (
        df[review_column].astype(str).str.strip()
    )

    # Remove empty reviews
    df = df[df[review_column] != ""]

    if df.empty:
        raise ValueError(
            "No valid customer reviews found."
        )

    return df


# 3. Extract customer reviews
def extract_reviews(df, review_column="review"):

    return df[review_column].tolist()

