def format_resume(sections: dict) -> str:
    output = "# Professional Summary\n" + sections["summary"] + "\n\n"
    output += "## Skills\n" + '\n'.join([f"- {s}" for s in sections["skills"]]) + "\n\n"
    output += "## Experience\n" + '\n'.join(sections["experience"]) + "\n\n"
    # Add education, other
    return output