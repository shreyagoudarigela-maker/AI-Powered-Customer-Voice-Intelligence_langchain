
from modules.llm import get_llm

# Initialize the LLM
llm = get_llm()

# Send a test message
response = llm.invoke(
    "Explain customer feedback analysis in two simple sentences."
)

# Display the response
print(response.content)
