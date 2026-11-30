"""Compare current skills with the skills required for a selected career."""
from career_recommender import CAREERS

def analyse_skill_gap(user_skills, career):
    if career not in CAREERS:
        raise ValueError("Career not found.")
    required = CAREERS[career]
    current = set(user_skills)
    return {
        "career": career,
        "matched": sorted(current & required),
        "missing": sorted(required - current),
        "coverage": round((len(current & required) / len(required)) * 100, 1)
    }
