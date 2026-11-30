# Career Guidance & Resume Intelligence

A beginner-friendly, command-line Python project that reads a resume, identifies selected skills, suggests related career paths, compares the resume with sample job descriptions, and shows possible skill gaps.

## Features
- Resume text extraction from PDF, DOCX and TXT files.
- Rule-based skill extraction from resume text.
- Career suggestions based on overlap with a small skill dictionary.
- Job-description matching using TF-IDF and cosine similarity.
- Skill-gap comparison for selected career paths.
- Local career guidance chatbot fallback.

## Technologies
Python, pypdf, python-docx, scikit-learn, TF-IDF, cosine similarity, python-dotenv.

## Setup
```bash
python -m pip install -r requirements.txt
```

## Run
Place a text-based PDF, DOCX or TXT resume in the `resumes` folder, then run:
```bash
python main.py
```

Choose option 1 to analyse the resume before using the recommendation, job matching and skill-gap options.

## Generative AI note
The chatbot currently uses a local rule-based fallback. It does not make external Generative AI API calls. An API integration can be added and tested only when an authorized API key and provider configuration are available. Never commit a real `.env` file or API key.

## Data and limitations
The included job descriptions are small illustrative examples stored in `data/jobs.json`; they are not live vacancies. Skill extraction uses a predefined keyword list and may miss synonyms or context. TF-IDF similarity is a text similarity score, not a probability of getting hired. Career suggestions are informational and should not be treated as guaranteed outcomes.

## Privacy
Use a sample or personal resume only with permission. Resume content is processed locally by this program and is not uploaded by the code.

## Folder structure
- `main.py`: command-line menu.
- `resume_parser.py`: PDF/DOCX/TXT text extraction.
- `skill_extractor.py`: keyword-based skill extraction.
- `career_recommender.py`: career suggestions.
- `job_matcher.py`: TF-IDF job matching.
- `skill_gap.py`: missing-skill comparison.
- `chatbot.py`: local career chatbot.
- `data/jobs.json`: illustrative job descriptions.
- `resumes/`: place resume files here.
- `outputs/`: reserved for generated outputs.

## Generative AI Integration

The project includes a Gemini-powered career guidance chatbot using the Google Gemini API.

### Features
- Provides AI-based career guidance.
- Answers questions about skills, resumes, jobs and interviews.
- Uses detected resume skills as additional context.
- Uses a local fallback response if the API is unavailable.
- Handles API errors without stopping the complete application.

### API Configuration

1. Install the required packages:

   ```bash
   pip install -r requirements.txt
   ```

2. Create a `.env` file in the project root directory.

3. Add the API key:

   ```env
   GEMINI_API_KEY=your_api_key_here
   ```

4. Run the application:

   ```bash
   python main.py
   ```

5. Select option 5 to use the career guidance chatbot.

### Model Used

Google Gemini 3.8 Flash

### Security

The API key is stored in the local `.env` file and is not included in the public repository. The `.env` file is excluded through `.gitignore`.

### Testing

The Gemini API connection was tested successfully with a career guidance question for a beginner Python learner. The chatbot returned an AI-generated response.

If the API request fails, the application uses its local fallback response.

## Sample Resume

A sample resume (`resumes/sample_resume.txt`) is included in the project for testing and demonstration purposes.

Users can select this resume from the menu or provide their own resume in PDF, DOCX or TXT format for analysis.
