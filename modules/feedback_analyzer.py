
from modules.llm import get_llm

from prompts.prompt_templates import feedback_analysis_prompt

from schemas.feedback_schema import FeedbackAnalysis

from langchain_core.output_parsers import PydanticOutputParser


def analyze_feedback(feedback):

    # 1. Initialize the LLM
    llm = get_llm()

    # 2. Create the output parser
    parser = PydanticOutputParser(
        pydantic_object=FeedbackAnalysis
    )

    # 3. Add format instructions
    structured_prompt = feedback_analysis_prompt.partial(
        format_instructions=parser.get_format_instructions()
    )

    # 4. Create the LangChain chain
    chain = structured_prompt | llm | parser

    # 5. Analyze customer feedback
    result = chain.invoke({
        "feedback": feedback
    })

    # 6. Return structured result
    return result
