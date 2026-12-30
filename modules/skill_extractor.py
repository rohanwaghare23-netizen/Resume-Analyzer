
# Skill Extractor Module

from modules.text_preprocessor import clean_text

import re

def extract_skills(resume_text):

    skills_database = [
        "python",
        "java",
        "sql",
        "html",
        "css",
        "javascript",
        "machine learning",
        "data science",
        "deep learning",
        "excel",
        "communication"
    ]

    clean_resume = clean_text(resume_text)

    found_skills = []

    for skill in skills_database:

        pattern = r"\b" + re.escape(skill) + r"\b"

        if re.search(pattern, clean_resume):
            found_skills.append(skill)

    return found_skills
