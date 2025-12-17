from langchain.chains.llm import LLMChain

from src.prompts import load_prompt  # Assume a loader for yaml
from src.llm import llm

# Similar to analyzer, but with section-specific rewrite tools
def rewrite_sections(sections: dict, keywords: dict, role: str) -> dict:
    # Use LLMChain for each section
    # Example for summary:
    prompt = load_prompt("rewriter_summary").format(role=role, keywords=keywords)
    chain = LLMChain(llm=llm, prompt=prompt)
    sections["summary"] = chain.run(sections["summary"])
    # Repeat for skills, experience, etc.
    return sections