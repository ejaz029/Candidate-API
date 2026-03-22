import re
from typing import Any

import pdfplumber

skills_db = ["Python", "Java", "SQL", "FastAPI", "Machine Learning"]


def parse_resume(file_path: str) -> dict[str, Any]:
    text = ""

    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""

    email = re.findall(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", text)
    email = email[0] if email else None

    name = text.split("\n")[0] if text else "Unknown"

    found_skills = [skill for skill in skills_db if skill.lower() in text.lower()]

    return {"name": name, "email": email, "skills": found_skills}

