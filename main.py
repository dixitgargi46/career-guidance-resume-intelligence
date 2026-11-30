"""Career Guidance & Resume Intelligence - command-line application."""
from pathlib import Path
from resume_parser import extract_text
from skill_extractor import extract_skills
from career_recommender import recommend_careers, CAREERS
from job_matcher import match_jobs
from skill_gap import analyse_skill_gap
from chatbot import get_response

ROOT = Path(__file__).parent
RESUME_DIR = ROOT / "resumes"

def choose_resume():
    RESUME_DIR.mkdir(exist_ok=True)
    files = sorted([p for p in RESUME_DIR.iterdir()
                    if p.is_file() and p.suffix.lower() in {".pdf", ".docx", ".txt"}])
    if not files:
        print("\nNo resume found in the 'resumes' folder.")
        print("Add a PDF, DOCX or TXT resume to that folder, then run the program again.")
        return None
    print("\nAvailable resumes:")
    for i, path in enumerate(files, start=1):
        print(f"{i}. {path.name}")
    while True:
        choice = input("Choose resume number: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(files):
            return files[int(choice) - 1]
        print("Please enter a valid number.")

def show_skills(skills):
    print("\nDetected skills:")
    print(", ".join(skills) if skills else "No known skills detected. Add more detail to the resume.")

def run_chatbot(skills):
    print("\nCareer chatbot (type 'exit' to return to menu).")
    while True:
        question = input("\nYou: ").strip()
        if question.lower() == "exit":
            break
        if question:
            print("Assistant:", get_response(question, skills))

def main():
    print("=" * 58)
    print("       CAREER GUIDANCE & RESUME INTELLIGENCE")
    print("=" * 58)
    resume_text = None
    skills = []

    while True:
        print("\nMAIN MENU")
        print("1. Analyse a resume")
        print("2. Get career recommendations")
        print("3. Match resume with sample jobs")
        print("4. Check skill gap for a career")
        print("5. Open career guidance chatbot")
        print("6. Exit")
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            path = choose_resume()
            if path:
                try:
                    resume_text = extract_text(path)
                    skills = extract_skills(resume_text)
                    print(f"\nResume loaded: {path.name}")
                    show_skills(skills)
                    print("\nResume analysis completed.")
                except Exception as error:
                    print(f"\nCould not analyse resume: {error}")
        elif choice == "2":
            if not skills:
                print("\nPlease analyse a resume first (option 1).")
                continue
            print("\nCareer recommendations (skill overlap, not a hiring prediction):")
            for item in recommend_careers(skills):
                print(f"\n{item['career']} - {item['score']}% skill coverage")
                print("Matched:", ", ".join(item["matched"]) if item["matched"] else "None")
        elif choice == "3":
            if not resume_text:
                print("\nPlease analyse a resume first (option 1).")
                continue
            print("\nJob matches using TF-IDF and cosine similarity:")
            for item in match_jobs(resume_text):
                print(f"{item['title']}: {item['score']}% similarity")
        elif choice == "4":
            if not skills:
                print("\nPlease analyse a resume first (option 1).")
                continue
            careers = list(CAREERS.keys())
            print("\nChoose a career:")
            for i, career in enumerate(careers, 1):
                print(f"{i}. {career}")
            selected = input("Enter career number: ").strip()
            if selected.isdigit() and 1 <= int(selected) <= len(careers):
                result = analyse_skill_gap(skills, careers[int(selected)-1])
                print(f"\nSkill coverage for {result['career']}: {result['coverage']}%")
                print("Skills you have:", ", ".join(result["matched"]) or "None from this career list")
                print("Skills to develop:", ", ".join(result["missing"]) or "No missing skills in this list")
            else:
                print("Invalid choice.")
        elif choice == "5":
            run_chatbot(skills)
        elif choice == "6":
            print("\nThank you for using Career Guidance & Resume Intelligence.")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 6.")

if __name__ == "__main__":
    main()
