"""Recommend career paths using extracted skills."""
CAREERS = {
    "Python Developer": {"python", "sql", "git", "api", "problem solving"},
    "Data Analyst": {"excel", "sql", "python", "data analysis", "data visualization", "statistics"},
    "Web Developer": {"html", "css", "javascript", "python", "git"},
    "Machine Learning Intern": {"python", "machine learning", "numpy", "pandas", "scikit-learn", "statistics"},
    "Database Assistant": {"sql", "excel", "database", "communication"}
}

def recommend_careers(user_skills, limit=3):
    user_set = set(user_skills)
    results = []
    for career, required in CAREERS.items():
        matched = sorted(user_set & required)
        score = (len(matched) / len(required)) * 100
        results.append({
            "career": career,
            "score": round(score, 1),
            "matched": matched,
            "required": sorted(required)
        })
    return sorted(results, key=lambda item: item["score"], reverse=True)[:limit]
