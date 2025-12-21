# src/llm.py
from langchain_openai import ChatOpenAI
# from langchain_grok import ChatGrok  # Uncomment when available
from dotenv import load_dotenv
import os

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

# Choose your LLM here — central configuration
def get_llm(temperature: float = 0.1, model: str = "gpt-4o"):
    """
    Factory function to get the configured LLM.
    Use low temperature for structured, factual tasks like resume rewriting.
        # api_key = os.getenv("OPENAI_API_KEY")

    """


    if not api_key:
        raise ValueError("OPENAI_API_KEY not found in environment variables")
    print("i made it here")
    return ChatOpenAI(
        model=model,
        temperature=temperature,
        max_tokens=2048,
        # streaming=True,  # Optional for better UX in web apps
    )

# Default LLM instance for most agents (low temperature = consistent, factual)
llm = get_llm(temperature=0.2)

# Optional: Higher temperature variant for creative tasks
# creative_llm = get_llm(temperature=0.7)