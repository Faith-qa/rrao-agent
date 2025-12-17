from src.utils.metrics import diff_texts, compute_ats_score

def validate(original: dict, rewritten: dict, jd: str) -> dict:
    issues = []
    for section in original:
        diff = diff_texts(original[section], rewritten[section])
        # Check for additions
        if any(line.startswith('+') for line in diff):
            issues.append(f"Potential fabrication in {section}")
    ats_compliant = True  # Run ATS check prompt
    score = compute_ats_score('\n'.join(original.values()), '\n'.join(rewritten.values()), jd)
    return {"valid": not issues, "issues": issues, "ats_score": score, "compliant": ats_compliant}