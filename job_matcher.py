"""Match resume text against sample job descriptions using TF-IDF."""
import json
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

JOBS_FILE = Path(__file__).parent / "data" / "jobs.json"

def load_jobs():
    with open(JOBS_FILE, "r", encoding="utf-8") as file:
        return json.load(file)

def match_jobs(resume_text, jobs=None):
    jobs = jobs or load_jobs()
    descriptions = [resume_text] + [job["description"] for job in jobs]
    vectorizer = TfidfVectorizer(stop_words="english")
    matrix = vectorizer.fit_transform(descriptions)
    scores = cosine_similarity(matrix[0:1], matrix[1:]).flatten()
    results = []
    for job, score in zip(jobs, scores):
        results.append({"title": job["title"], "score": round(float(score) * 100, 2),
                        "description": job["description"], "skills": job.get("skills", [])})
    return sorted(results, key=lambda item: item["score"], reverse=True)
