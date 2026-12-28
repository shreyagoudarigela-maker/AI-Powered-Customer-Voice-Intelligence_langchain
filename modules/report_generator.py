
import pandas as pd
from io import BytesIO
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter


def format_worksheet(worksheet):

    # Style header row
    for cell in worksheet[1]:
        cell.font = Font(
            bold=True,
            color="FFFFFF",
            size=11
        )

        cell.fill = PatternFill(
            start_color="1F4E78",
            end_color="1F4E78",
            fill_type="solid"
        )

        cell.alignment = Alignment(
            horizontal="center",
            vertical="center",
            wrap_text=True
        )

    # Automatically adjust column widths
    for column_cells in worksheet.columns:

        max_length = 0
        column_letter = get_column_letter(
            column_cells[0].column
        )

        for cell in column_cells:

            if cell.value:
                max_length = max(
                    max_length,
                    len(str(cell.value))
                )

        worksheet.column_dimensions[
            column_letter
        ].width = min(max_length + 4, 55)

    # Wrap text in all cells
    for row in worksheet.iter_rows(min_row=2):

        for cell in row:
            cell.alignment = Alignment(
                vertical="top",
                wrap_text=True
            )

    # Freeze header row
    worksheet.freeze_panes = "A2"

    # Enable filters
    if worksheet.max_row > 1:
        worksheet.auto_filter.ref = worksheet.dimensions

    # Adjust header height
    worksheet.row_dimensions[1].height = 30


def generate_excel_report(results, comparison_df=None):

    # Recurring Issues
    issues_data = []

    for issue in results.recurring_issues:
        issues_data.append({
            "Issue Name": issue.issue_name,
            "Description": issue.description,
            "Customer Impact": issue.customer_impact,
            "Supporting Evidence": "\n".join(issue.evidence)
        })

    issues_df = pd.DataFrame(issues_data)

    # Feature Requests
    features_data = []

    for feature in results.feature_requests:
        features_data.append({
            "Feature Name": feature.feature_name,
            "Reason": feature.reason,
            "Supporting Evidence": "\n".join(feature.evidence)
        })

    features_df = pd.DataFrame(features_data)

    # Recommendations
    recommendations_data = []

    for recommendation in results.recommendations:
        recommendations_data.append({
            "Recommendation": recommendation.recommendation,
            "Reason": recommendation.reason,
            "Priority": recommendation.priority,
            "Supporting Evidence": "\n".join(
                recommendation.supporting_evidence
            )
        })

    recommendations_df = pd.DataFrame(
        recommendations_data
    )

    # Generate Excel workbook
    output = BytesIO()

    with pd.ExcelWriter(
        output,
        engine="openpyxl"
    ) as writer:

        issues_df.to_excel(
            writer,
            sheet_name="Recurring Issues",
            index=False
        )

        features_df.to_excel(
            writer,
            sheet_name="Feature Requests",
            index=False
        )

        recommendations_df.to_excel(
            writer,
            sheet_name="Recommendations",
            index=False
        )

        if comparison_df is not None:
            comparison_df.to_excel(
                writer,
                sheet_name="Version Comparison",
                index=False
            )

        # Apply formatting to every worksheet
        for worksheet in writer.book.worksheets:
            format_worksheet(worksheet)

    output.seek(0)

    return output.getvalue()

