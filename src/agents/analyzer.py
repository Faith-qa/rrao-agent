import json

from langchain.agents import AgentExecutor, create_react_agent
from langchain.tools import Tool
from src.utils.keywords import extract_keywords
from src.prompts import load_prompt  # Assume a loader for yaml
from src.llm import llm
# Tools for analyzer (e.g., keyword extraction)
tools = [
    Tool(name="extract_keywords", func=lambda jd: extract_keywords(jd, load_prompt("analyzer_keywords")), description="Extract JD keywords")
    # Add gaps tool similarly
]

agent = create_react_agent(llm=llm, tools=tools, prompt=... )  # Custom prompt for analysis

def analyze(resume_sections: dict, jd: str) -> dict:
    executor = AgentExecutor(agent=agent, tools=tools)
    result = executor.run(input={"resume_sections": resume_sections, "jd": jd})
    return json.loads(result)  # {"keywords": ..., "gaps": ...}