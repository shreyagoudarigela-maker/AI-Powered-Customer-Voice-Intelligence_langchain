
from modules.llm import get_llm
from prompts.prompt_templates import bulk_analysis_prompt
from schemas.bulk_schema import BulkAnalysisResult
from langchain_core.output_parsers import PydanticOutputParser


def analyze_bulk_feedback(feedback_list):

    llm = get_llm()

    parser = PydanticOutputParser(
        pydantic_object=BulkAnalysisResult
    )

    structured_prompt = bulk_analysis_prompt.partial(
        format_instructions=parser.get_format_instructions()
    )

    # Generate the AI response first
    prompt_value = structured_prompt.invoke({
        "feedback_list": feedback_list
    })

    response = llm.invoke(prompt_value)

    # Display the original AI response in the terminal
    print("\n========== RAW AI RESPONSE ==========")
    print(response.content)
    print("========== END AI RESPONSE ==========\n")

    # Convert the response into the required Pydantic format
    result = parser.parse(response.content)

    return result

