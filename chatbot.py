
"""Gemini-powered career guidance chatbot with local fallback."""

import os
from dotenv import load_dotenv
from google import genai

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

client = None

if API_KEY:
    try:
        client = genai.Client(api_key=API_KEY)
    except Exception:
        client = None


def local_response(question, skills=None):
    q = question.lower()
    skills = skills or []

    if any(word in q for word in ["skill", "learn", "improve"]):
        if skills:
            return (
                "Your detected skills are: " + ", ".join(skills) +
                ". Choose a target career and learn the missing skills."
            )
        return "Start with Python, communication, problem solving and basic computer skills."

    if any(word in q for word in ["resume", "cv"]):
        return "Keep your resume clear and honest. Include education, projects, skills and contact details."

    if any(word in q for word in ["interview", "job"]):
        return "Read the job description, revise the required skills and practise explaining your projects."

    if any(word in q for word in ["career", "role", "field"]):
        return "Explore Data Analyst, Python Developer, Web Developer and Machine Learning Intern roles."

    return "I am the local career guidance chatbot. Ask me about careers, skills, resumes, jobs or interviews."


def get_response(question, skills=None):
    skills = skills or []

    if client is None:
        return local_response(question, skills)

    prompt = f"""
You are a helpful career guidance assistant.
Give simple, practical and beginner-friendly career advice.
Do not guarantee jobs or make false claims.

User's detected skills: {", ".join(skills) if skills else "Not provided"}

User's question: {question}

Give a clear and useful answer.
"""

    try:
        response = client.models.generate_content(
            model="gemini-3.8-flash",
            contents=prompt
        )

        if response.text:
            return response.text.strip()

        return local_response(question, skills)

    except Exception as error:
        print("Gemini API error:", str(error))
        return (
            "Gemini could not respond right now. "
            "Using local guidance instead.\n\n"
            + local_response(question, skills)
        )

