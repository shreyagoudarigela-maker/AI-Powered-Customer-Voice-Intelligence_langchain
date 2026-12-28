
import streamlit as st

from modules.feedback_analyzer import analyze_feedback
from modules.bulk_processor import process_bulk_feedback
from modules.summary_generator import generate_management_summary

from modules.version_comparator import (
    analyze_version_feedback,
    create_version_comparison_table
)

from modules.analytics import (
    get_issue_chart_data,
    get_recommendation_priority_data
)

from modules.report_generator import generate_excel_report


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Customer Voice Intelligence",
    page_icon="📊",
    layout="wide"
)

st.title("AI-Powered Customer Voice Intelligence")

st.write(
    "Transform customer feedback into actionable "
    "product improvement insights using Generative AI."
)


# --------------------------------------------------
# SIDEBAR NAVIGATION
# --------------------------------------------------

st.sidebar.title("Navigation")

option = st.sidebar.radio(
    "Select Analysis Type",
    [
        "Individual Feedback Analysis",
        "Bulk Feedback Analysis"
    ]
)


# ==================================================
# INDIVIDUAL FEEDBACK ANALYSIS
# ==================================================

if option == "Individual Feedback Analysis":

    st.header("Individual Customer Feedback")

    feedback = st.text_area(
        "Enter Customer Feedback",
        placeholder="Example: My payment fails during checkout..."
    )

    if st.button("Analyze Feedback"):

        if feedback.strip():

            try:
                with st.spinner(
                    "AI is analyzing customer feedback..."
                ):
                    result = analyze_feedback(feedback)

                st.success("Feedback analysis completed!")

                st.subheader("Analysis Results")

                col1, col2 = st.columns(2)

                with col1:
                    st.metric(
                        "Sentiment",
                        result.sentiment
                    )

                with col2:
                    st.metric(
                        "Category",
                        result.category
                    )

                st.subheader("Main Issue")
                st.write(result.main_issue)

                st.subheader("Feature Request")
                st.write(result.feature_request)

                st.subheader("Suggested Action")
                st.info(result.suggested_action)

            except Exception as e:
                st.error(f"Analysis failed: {e}")

        else:
            st.warning("Please enter customer feedback.")


# ==================================================
# BULK FEEDBACK ANALYSIS
# ==================================================

elif option == "Bulk Feedback Analysis":

    st.header("Bulk Customer Feedback Analysis")

    uploaded_file = st.file_uploader(
        "Upload Customer Feedback File",
        type=["csv", "xlsx"]
    )

    if uploaded_file is not None:

        if st.button("Analyze All Feedback"):

            try:

                # ----------------------------------
                # BULK ANALYSIS
                # ----------------------------------

                with st.spinner(
                    "AI is analyzing customer feedback..."
                ):
                    cleaned_df, results = process_bulk_feedback(
                        uploaded_file
                    )

                st.success(
                    "Bulk analysis completed successfully!"
                )

                st.metric(
                    "Total Customer Reviews",
                    len(cleaned_df)
                )

                # ----------------------------------
                # RECURRING CUSTOMER ISSUES
                # ----------------------------------

                st.subheader("Recurring Customer Issues")

                if results.recurring_issues:

                    for issue in results.recurring_issues:

                        with st.expander(issue.issue_name):

                            st.write(
                                "**Description:**",
                                issue.description
                            )

                            st.write(
                                "**Customer Impact:**",
                                issue.customer_impact
                            )

                            st.write("**Supporting Evidence:**")

                            for evidence in issue.evidence:
                                st.write(f"- {evidence}")

                else:
                    st.info("No recurring issues identified.")

                # ----------------------------------
                # FEATURE REQUESTS
                # ----------------------------------

                st.subheader("Customer Feature Requests")

                if results.feature_requests:

                    for feature in results.feature_requests:

                        with st.expander(feature.feature_name):

                            st.write(
                                "**Reason:**",
                                feature.reason
                            )

                            st.write("**Supporting Evidence:**")

                            for evidence in feature.evidence:
                                st.write(f"- {evidence}")

                else:
                    st.info("No feature requests identified.")

                # ----------------------------------
                # PRODUCT RECOMMENDATIONS
                # ----------------------------------

                st.subheader(
                    "Product Improvement Recommendations"
                )

                if results.recommendations:

                    for index, recommendation in enumerate(
                        results.recommendations,
                        start=1
                    ):

                        st.write(
                            f"**Recommendation {index}**"
                        )

                        st.write(
                            recommendation.recommendation
                        )

                        st.write(
                            "**Reason:**",
                            recommendation.reason
                        )

                        st.write(
                            "**Priority:**",
                            recommendation.priority
                        )

                        st.write("**Supporting Evidence:**")

                        for evidence in (
                            recommendation.supporting_evidence
                        ):
                            st.write(f"- {evidence}")

                        st.divider()

                else:
                    st.info(
                        "No product recommendations generated."
                    )

                # ----------------------------------
                # MANAGEMENT SUMMARY
                # ----------------------------------

                st.subheader("AI Management Summary")

                with st.spinner(
                    "Generating management summary..."
                ):

                    summary = generate_management_summary(
                        results
                    )

                st.write(summary)

                # ----------------------------------
                # PRODUCT VERSION ANALYSIS
                # ----------------------------------

                st.divider()

                st.header("Product Version Analysis")

                comparison_df = None

                if "product_version" in cleaned_df.columns:

                    try:

                        with st.spinner(
                            "Analyzing feedback version by version..."
                        ):

                            version_results = analyze_version_feedback(
                                cleaned_df
                            )

                            comparison_df = (
                                create_version_comparison_table(
                                    cleaned_df,
                                    version_results
                                )
                            )

                        st.success(
                            "Product version analysis completed!"
                        )

                        st.subheader("Version-wise Comparison")

                        st.dataframe(
                            comparison_df,
                            use_container_width=True,
                            hide_index=True
                        )

                    except Exception as e:

                        st.error(
                            f"Version analysis failed: {e}"
                        )

                else:

                    st.info(
                        "Product version comparison is unavailable. "
                        "Include a 'product_version' column "
                        "in your uploaded file."
                    )

                # ----------------------------------
                # ANALYTICS DASHBOARD
                # ----------------------------------

                st.divider()

                st.header("Customer Feedback Analytics")

                # Recurring Issues Chart

                st.subheader("Recurring Customer Issues")

                issue_chart_data = get_issue_chart_data(
                    results
                )

                if not issue_chart_data.empty:

                    st.bar_chart(
                        issue_chart_data.set_index("Issue")
                    )

                else:
                    st.info(
                        "No recurring issue data available."
                    )

                # Recommendation Priority Chart

                st.subheader(
                    "Recommendation Priority Distribution"
                )

                priority_chart_data = (
                    get_recommendation_priority_data(results)
                )

                if not priority_chart_data.empty:

                    st.bar_chart(
                        priority_chart_data.set_index(
                            "Priority"
                        )
                    )

                else:
                    st.info(
                        "No recommendation priority data available."
                    )

                # ----------------------------------
                # DOWNLOAD EXCEL REPORT
                # ----------------------------------

                st.divider()

                st.header("Download Analysis Report")

                excel_report = generate_excel_report(
                    results,
                    comparison_df
                )

                st.download_button(
                    label="📥 Download Excel Report",
                    data=excel_report,
                    file_name=(
                        "customer_voice_analysis_report.xlsx"
                    ),
                    mime=(
                        "application/vnd.openxmlformats-officedocument."
                        "spreadsheetml.sheet"
                    )
                )

            except Exception as e:

                st.error(
                    f"Bulk analysis failed: {e}"
                )


