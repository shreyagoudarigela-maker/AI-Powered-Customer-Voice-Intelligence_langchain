from modules.llm import get_llm
from prompts.prompt_templates import summary_prompt

def generate_management_summary(analysis):
    llm = get_llm()

    chain = summary_prompt | llm

    result = chain.invoke({
        "analysis": str(analysis)
    })

    return result.content