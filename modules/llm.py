
import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Load environment variables from .env
load_dotenv()

# Get Groq API key
groq_api_key = os.getenv("GROQ_API_KEY")

# Check whether API key exists
if not groq_api_key:
    raise ValueError("GROQ_API_KEY not found. Check your .env file.")

# Initialize Groq Chat Model

def get_llm():
    llm = ChatGroq(
        model="openai/gpt-oss-20b",
        api_key=groq_api_key,
        max_tokens=4096,
        temperature=0
    )
    return llm

