from modules.llm import get_llm

from prompts.prompt_templates import feedback_analysis_prompt

from schemas.feedback_schema import FeedbackAnalysis

from langchain_core.output_parsers import PydanticOutputParser


# 1. Initialize the LLM
llm = get_llm()


# 2. Create the output parser
parser = PydanticOutputParser(
    pydantic_object=FeedbackAnalysis
)


# 3. Add format instructions to the prompt
structured_prompt = feedback_analysis_prompt.partial(
    format_instructions=parser.get_format_instructions()
)


# 4. Create the LangChain chain
chain = structured_prompt | llm | parser


# 5. Provide customer feedback
feedback = """
The application is very slow, and my payment
fails whenever I place an order.
"""


# 6. Generate structured output
result = chain.invoke({
    "feedback": feedback
})


# 7. Display the result
print("\n--- STRUCTURED FEEDBACK ANALYSIS ---")

print(result)

print("\n--- INDIVIDUAL FIELDS ---")

print("Sentiment:", result.sentiment)
print("Category:", result.category)
print("Main Issue:", result.main_issue)
print("Feature Request:", result.feature_request)
print("Suggested Action:", result.suggested_action)