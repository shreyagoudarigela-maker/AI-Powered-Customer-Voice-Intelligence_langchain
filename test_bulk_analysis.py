
from modules.llm import get_llm

from prompts.prompt_templates import bulk_analysis_prompt

from schemas.bulk_schema import BulkAnalysisResult

from langchain_core.output_parsers import PydanticOutputParser


# 1. Initialize the LLM
llm = get_llm()


# 2. Create the output parser
parser = PydanticOutputParser(
    pydantic_object=BulkAnalysisResult
)


# 3. Add format instructions to the prompt
structured_prompt = bulk_analysis_prompt.partial(
    format_instructions=parser.get_format_instructions()
)


# 4. Create the LangChain chain
chain = structured_prompt | llm | parser


# 5. Provide sample customer reviews
feedback_list = """
1. Payment fails frequently during checkout.
2. The application takes too long to load.
3. Please add dark mode.
4. Payment gets stuck when placing orders.
5. Customer support takes too long to respond.
6. I would like to have multiple payment options.
7. The app crashes when I try to complete my payment.
"""


# 6. Generate structured bulk analysis
result = chain.invoke({
    "feedback_list": feedback_list
})


# 7. Display the results
print("\n--- BULK CUSTOMER FEEDBACK ANALYSIS ---")

print(result.model_dump_json(indent=4))
