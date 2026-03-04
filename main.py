from fastapi import FastAPI, UploadFile, File, Form
from resume_parser import extract_text_from_pdf
from ats_scoring import keyword_match
from semantic_match import semantic_score
from ai_feedback import generate_feedback
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/analyze")

async def analyze_resume(
    file: UploadFile = File(...),
    job_desc: str = Form(...)
):

    resume_text = extract_text_from_pdf(file.file)

    ats_score, keywords = keyword_match(resume_text,job_desc)

    semantic = semantic_score(resume_text,job_desc)

    final_score = (ats_score * 0.6) + (semantic * 0.4)

    feedback = generate_feedback(resume_text,job_desc,final_score)

    return {
        "final_score": round(final_score,2),
        "ats_score": ats_score,
        "semantic_score": semantic,
        "matched_keywords": keywords[:10],
        "feedback": feedback
    }