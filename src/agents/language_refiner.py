from langchain.chains.llm import LLMChain

from src.llm import llm
from src.prompts import load_prompt


def refine_text(text: str) -> str:
    prompt = load_prompt("language_refiner")
    chain = LLMChain(llm=llm, prompt=prompt)
    return chain.run(text)