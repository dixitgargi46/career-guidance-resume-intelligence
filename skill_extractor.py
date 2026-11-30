"""Identify known skills from resume text."""
import re

SKILL_LIST = [
    "python", "c++", "java", "javascript", "html", "css", "sql",
    "excel", "power bi", "tableau", "machine learning", "deep learning",
    "data analysis", "data visualization", "numpy", "pandas",
    "scikit-learn", "git", "communication", "problem solving",
    "teamwork", "leadership", "api", "database", "statistics",
    "artificial intelligence", "natural language processing"
]

def extract_skills(text):
    text_lower = text.lower()
    found = []
    for skill in SKILL_LIST:
        pattern = r"(?<![a-z0-9])" + re.escape(skill) + r"(?![a-z0-9])"
        if re.search(pattern, text_lower):
            found.append(skill)
    return sorted(found)
