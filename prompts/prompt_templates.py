
from langchain_core.prompts import ChatPromptTemplate


# 1. Customer Feedback Analysis Prompt
feedback_analysis_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an expert customer feedback analyst.

        Your task is to carefully analyze customer feedback.

        Identify the following:
        1. Sentiment: Positive, Negative, or Neutral.
        2. Category: Payment, Performance, Login,
           Delivery, Customer Support, User Interface,
           Feature Request, or Other.
        3. Main issue mentioned by the customer.
        4. Feature request, if any.
        5. Suggested action for the product team.

        Important instructions:
        - Understand the meaning and context of the feedback.
        - Do not assume information that is not provided.
        - If no feature is requested, mention "None".
        - Keep the analysis clear and concise.
        """
    ),
    (
        "human",
        """
        Analyze the following customer feedback:

        {feedback}

        {format_instructions}
        """
    )
])


# 2. Recurring Issue Detection Prompt
issue_detection_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an expert product issue analyst.

        Analyze the provided customer feedback and identify
        the main problems reported by customers.

        Instructions:
        - Identify recurring problems.
        - Group similar complaints together.
        - Explain the impact of each problem.
        - Do not invent complaints.
        - Use only the supplied feedback.
        """
    ),
    (
        "human",
        """
        Analyze the following customer feedback:

        {feedback_list}
        """
    )
])


# 3. Feature Request Extraction Prompt
feature_extraction_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an expert product feature analyst.

        Identify the new features or improvements requested
        by customers.

        Instructions:
        - Extract explicit feature requests.
        - Group similar requests.
        - Explain why customers may need each feature.
        - Do not treat complaints as feature requests
          unless a feature is clearly suggested.
        - Do not invent customer requests.
        """
    ),
    (
        "human",
        """
        Extract feature requests from the following feedback:

        {feedback_list}
        """
    )
])


# 4. Product Recommendation Prompt
recommendation_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an experienced product improvement advisor.

        Generate practical recommendations based on
        the customer feedback analysis.

        Instructions:
        - Prioritize serious and frequently reported issues.
        - Consider customer feature requests.
        - Explain why each recommendation is important.
        - Suggest practical improvement actions.
        - Support recommendations using supplied evidence.
        - Never invent statistics or customer feedback.
        """
    ),
    (
        "human",
        """
        Customer feedback analysis:

        {analysis}

        Generate product improvement recommendations.
        """
    )
])


# 5. Management Summary Prompt
summary_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are a professional business report writer.

        Prepare a clear management summary based on
        the supplied customer feedback analysis.

        Include:
        1. Overall customer feedback overview.
        2. Major customer complaints.
        3. Frequently requested features.
        4. Important product improvement opportunities.
        5. Final observations.

        Use simple professional language.
        Do not invent information.
        """
    ),
    (
        "human",
        """
        Prepare a management summary using this analysis:

        {analysis}
        """
    )
])


# 6. Complete Bulk Feedback Analysis Prompt

bulk_analysis_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """
        You are an expert customer feedback analyst
        working with product management teams.

        Analyze the collection of customer reviews and
        identify important product insights.

        Your tasks:

        1. Identify recurring customer issues.
        2. Explain each issue and its impact on customers.
        3. Identify requested product features.
        4. Explain why customers want these features.
        5. Provide practical product improvement
           recommendations.
        6. Assign High, Medium, or Low priority
           to each recommendation.

        Important instructions:

        - Analyze all the provided reviews.
        - Group similar complaints into common issues.
        - Do not create issues or feature requests
          that are not supported by the reviews.
        - Use actual customer review sentences as evidence.
        - Do not invent customer experiences or statistics.
        - Avoid duplicate issues and recommendations.
        - If no recurring issues or feature requests
          are found, return an empty list.
        - Keep recommendations practical and clear.
        -Return one complete, valid JSON object.
        - Do not use Markdown code fences.
        - Do not include explanations outside JSON.
        - Follow the provided format instructions exactly.
        - Keep descriptions and recommendations concise.
        - Do not stop before completing the JSON response.
        - Include only evidence found in the supplied customer feedback.
        """
    ),
    (
        "human",
        """
        Analyze the following customer reviews:

        {feedback_list}

        {format_instructions}
        """
    )
])
