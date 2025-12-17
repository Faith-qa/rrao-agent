import spacy
import re

nlp = spacy.load("en_core_web_sm")

def parse_resume(resume_text: str) -> dict:
    """Parse resume into sections using regex and NLP."""
    sections = {
        "summary": "",
        "skills": [],
        "experience": [],
        "education": [],
        "other": {}
    }
    lines = resume_text.splitlines()
    current_section = None
    for line in lines:
        line = line.strip()
        if re.match(r"^(Professional Summary|Summary|Objective)$", line, re.I):
            current_section = "summary"
        elif re.match(r"^(Skills|Technical Skills)$", line, re.I):
            current_section = "skills"
        elif re.match(r"^(Experience|Work Experience|Professional Experience)$", line, re.I):
            current_section = "experience"
        elif re.match(r"^(Education|Qualifications)$", line, re.I):
            current_section = "education"
        elif re.match(r"^(Projects|Certifications|.*)$", line, re.I):
            current_section = "other"

        if current_section == "summary":
            sections["summary"] += line + "\n"
        elif current_section == "skills":
            if line: sections["skills"].append(line)
        elif current_section == "experience":
            if line: sections["experience"].append(line)  # TODO: Group by job
        elif current_section == "education":
            if line: sections["education"].append(line)
        elif current_section:
            sections["other"].setdefault(current_section, []).append(line)

    # Use NLP for better entity detection if needed
    doc = nlp(resume_text)
    # ... (expand for dates, etc.)

    return sections