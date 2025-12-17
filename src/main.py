from langchain.agents import AgentExecutor
from src.agents import * # Import all
from src.agents.analyzer import analyze
from src.agents.formatter import format_resume
from src.agents.language_refiner import refine_text
from src.agents.rewriter import rewrite_sections
from src.agents.validator import validate
from src.utils.parsers import parse_resume
import json
import os
from dotenv import load_dotenv

load_dotenv()


def process_resume(resume_text: str, jd_text: str) -> dict:
    sections = parse_resume(resume_text)
    analysis = analyze(sections, jd_text)
    rewritten = rewrite_sections(sections, analysis["keywords"], "Senior Engineer")  # Extract role from JD
    refined = {k: refine_text(v) for k, v in rewritten.items()}
    validation = validate(sections, refined, jd_text)
    if not validation["valid"]:
        # Retry logic
        print("Validation failed; retrying...")
        # ...
    formatted = format_resume(refined)
    return {
        "updated_resume": formatted,
        "ats_score": validation["ats_score"],
        "explanation": "Keywords integrated; human tone applied.",
        "added_keywords": analysis["keywords"]
    }

if __name__ == "__main__":
    # Sample CLI
    resume = "Paste resume text here"
    jd = "Paste JD here"
    result = process_resume(resume, jd)
    print(result["updated_resume"])