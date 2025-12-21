import json
import re
from langchain_core.prompts import PromptTemplate

from src.prompts.loader import load_prompt  # use your actual loader path
from src.llm import llm


def _parse_json(text: str) -> dict:
    """Parse JSON reliably even if the model adds extra text."""
    text = text.strip()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        m = re.search(r"\{.*\}", text, re.DOTALL)
        if not m:
            raise RuntimeError(f"Expected JSON but got:\n{text}")
        return json.loads(m.group(0))


def analyze(resume_sections: dict, jd: str) -> dict:
    # 1) Keywords from JD
    kw_template = load_prompt("analyzer_keywords")
    kw_prompt = PromptTemplate.from_template(kw_template)

    kw_msg = kw_prompt.format(job_description=jd)
    kw_raw = llm.invoke(kw_msg).content
    keywords_by_category = _parse_json(kw_raw)

    # Flatten keywords for downstream use
    flat_keywords = []
    for k in ("skills", "responsibilities", "tools"):
        flat_keywords.extend(keywords_by_category.get(k, []))

    # 2) Gaps between resume and keywords
    gaps_template = load_prompt("analyzer_gaps")
    gaps_prompt = PromptTemplate.from_template(gaps_template)

    gaps_msg = gaps_prompt.format(
        resume_sections=json.dumps(resume_sections, ensure_ascii=False),
        keywords=json.dumps(keywords_by_category, ensure_ascii=False),
    )
    gaps_raw = llm.invoke(gaps_msg).content
    gaps = _parse_json(gaps_raw)

    return {
        "keywords": flat_keywords,
        "keywords_by_category": keywords_by_category,
        "gaps": gaps,
    }
