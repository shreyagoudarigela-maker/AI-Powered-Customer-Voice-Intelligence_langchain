
from modules.llm import get_llm
from prompts.prompt_templates import feedback_analysis_prompt

# Initialize the LLM
llm = get_llm()

# Provide customer feedback
feedback = "The application is very slow, and my payment fails whenever I place an order."

# Generate messages using the prompt template
messages = feedback_analysis_prompt.format_messages(
    feedback=feedback
)

# Send the prompt to the LLM
response = llm.invoke(messages)

# Display the result
print(response.content)


