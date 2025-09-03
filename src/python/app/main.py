from fastapi import FastAPI, UploadFile
from app.utils.parsepdf import parse_pdf
from app.agents.resume_screener import extract_resume_data
from app.agents.jd_extractor import analyze_jd
from app.agents.candidate_evaluation import evaluate_candidate
from fastapi.responses import JSONResponse
import json

app = FastAPI()

@app.post("/screening/")
async def screening(resume: UploadFile):
    resume_text = parse_pdf(resume.file)
    resume_data_extracted = extract_resume_data(resume_text)
    
    jd_text = ""
    with open("../resources/JD-AI.pdf", "rb") as file:
        jd_text = parse_pdf(file)

    jd_analysis = analyze_jd(jd_text)

    candidate_evaluation = evaluate_candidate(resume_data_extracted, jd_analysis)

    result_json = json.loads(candidate_evaluation)
    return JSONResponse(content=result_json)
