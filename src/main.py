# src/main.py
from pathlib import Path
from dotenv import load_dotenv
import argparse
import json

from src.agents.analyzer import analyze
from src.agents.rewriter import rewrite_sections
from src.agents.language_refiner import refine_text
from src.agents.validator import validate
from src.agents.formatter import format_resume
from src.utils.parsers import parse_resume


# Load .env from project root (rrao-agent/.env), even when running from /src
load_dotenv(dotenv_path=Path(__file__).resolve().parents[1] / ".env")


def process_resume(resume_text: str, jd_text: str, role: str) -> dict:
    sections = parse_resume(resume_text)

    analysis = analyze(sections, jd_text)

    rewritten = rewrite_sections(sections, analysis["keywords"], role)
    refined = {k: refine_text(v) for k, v in rewritten.items()}

    validation = validate(sections, refined, jd_text)

    # If you want retry logic, do it here (optional)
    if not validation.get("valid", True):
        print("Validation failed; continuing with best effort output...")

    updated_resume = format_resume(refined)

    return {
        "updated_resume": updated_resume,
        "ats_score": validation.get("ats_score", None),
        "added_keywords": analysis.get("keywords", []),
        "validation": validation,
    }


def read_text_file(path: str) -> str:
    p = Path(path)
    if not p.exists():
        raise FileNotFoundError(f"File not found: {path}")
    return p.read_text(encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description="RRAO Agent: resume + JD -> updated ATS-friendly resume")
    parser.add_argument("--resume", required=True, help="Path to resume text file (resume.txt)")
    parser.add_argument("--jd", required=True, help="Path to job description text file (jd.txt)")
    parser.add_argument("--role", default="Senior Engineer", help="Target role title (default: Senior Engineer)")
    parser.add_argument("--out", default=None, help="Optional output file path for updated resume")
    parser.add_argument("--json", action="store_true", help="Print full JSON report instead of only the resume text")
    args = parser.parse_args()

    resume_text = read_text_file(args.resume)
    jd_text = read_text_file(args.jd)

    result = process_resume(resume_text, jd_text, args.role)

    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
        return

    # default: print resume only (as requested)
    output_text = result["updated_resume"]

    if args.out:
        Path(args.out).write_text(output_text, encoding="utf-8")
        print(f"✅ Updated resume saved to: {args.out}")
    else:
        print(output_text)


if __name__ == "__main__":
    main()
