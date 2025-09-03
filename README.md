# AI Resume Screener (FastAPI + Streamlit)

This project lets you upload a resume (PDF), extracts candidate information using OpenAI, parses a job description (from a PDF in `app/resources/`), and evaluates the candidate against the JD. It provides:
- A FastAPI backend with a single endpoint to process resumes
- A Streamlit UI for quick manual testing


## Features
- PDF text extraction with PyPDF2
- Candidate detail extraction via OpenAI Chat Completions
- JD analysis via OpenAI (reads `app/resources/JD-AI.pdf`)
- Candidate evaluation based on skill match and experience range
- Simple UI to upload a resume and view results


## Project structure
```
.
├─ requirements.txt
├─ README.md
├─ .env.example
└─ src/
   └─ python/
      └─ app/
         ├─ main.py                  # FastAPI app (POST /screening/)
         ├─ utils/
         │  ├─ parsepdf.py           # PDF text extraction
         │  └─ prompts.py            # Prompt templates for LLM calls
         ├─ agents/
         │  ├─ resume_screener.py    # Extract candidate details
         │  ├─ jd_extractor.py       # Extract JD requirements
         │  └─ candidate_evaluation.py # Evaluate candidate vs JD
         ├─ resources/
         │  └─ JD-AI.pdf             # Job description PDF used by backend
         └─ ui/
            └─ streamlit.py          # Simple UI to upload a resume
```


## Prerequisites
- Python 3.10+ (3.11/3.12/3.13 also OK)
- An OpenAI API key with access to the model used in code (`gpt-4.1-nano`)
- macOS/Linux/Windows supported


## Setup
1) Create and activate a virtual environment (recommended)

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2) Install dependencies

```bash
pip install -r requirements.txt
```

3) Configure environment variables

- Copy `.env.example` to `.env` and set your key:

```bash
cp .env.example .env
```

- Edit `.env` and fill in:

```
OPENAI_API_KEY=your_api_key_here
```


## Running the apps
Open two terminals (or panes):

- Terminal A: start the FastAPI backend

```bash
cd /Users/magizhan/Python/One/src/python
PYTHONPATH=/Users/magizhan/Python/One/src/python uvicorn app.main:app --reload
```

- Terminal B: start the Streamlit UI

```bash
streamlit run app/ui/streamlit.py
```

The Streamlit app will open in your browser at http://localhost:8501 and will call the API at http://localhost:8000.


## Using the API directly
Endpoint: `POST /screening/`
- Multipart form field name: `resume`
- File type: PDF

Example with curl:

```bash
curl -X POST \
  -F "resume=@/absolute/path/to/your_resume.pdf" \
  http://localhost:8000/screening/
```

Example JSON response (shape may vary):
```json
{
  "candidate_status": "Selected",
  "reason": "The candidate matches most core skills and has suitable experience.",
  "matched_skills": ["Python", "FastAPI", "LLMs"],
  "skill_match_percentage": 67,
  "experience": 5
}
```


## Changing the Job Description
The backend currently reads the JD from `app/resources/JD-AI.pdf` at request time. To evaluate against a different JD, replace that PDF with your own (keep the same filename) or update `app/main.py` to point to your desired file.


## Notes and customization
- Model: The agents use `gpt-4.1-nano` via the official OpenAI Python client. If your key does not have access to this model, change the model name in:
  - `app/agents/resume_screener.py`
  - `app/agents/jd_extractor.py`
  - `app/agents/candidate_evaluation.py`
- Streamlit server URL: If you run the API on a different host/port, update the URL in `app/ui/streamlit.py`.
- Skill/experience rules live in `app/prompts.py` and can be adjusted.


## Troubleshooting
- OpenAI auth errors (401/403): Ensure `OPENAI_API_KEY` is set in `.env` and the model is available for your account.
- PDF parsing issues: Confirm the file is a real PDF and not encrypted/scanned-only (text extraction may be limited for scanned PDFs).
- Connection errors from Streamlit UI: Verify the FastAPI server is running on `http://localhost:8000` and reachable.


## License
MIT (or your preferred license)
