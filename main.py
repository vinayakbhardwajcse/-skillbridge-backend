import json
import io
from fastapi import FastAPI, UploadFile, File, Form
from fastapi.middleware.cors import CORSMiddleware
from parsers.document_parser import extract_text
from skill_extractor import extract_skills_nlp
from matcher import compute_tfidf_match
from semantic_matcher import compute_semantic_match

app = FastAPI(title="SkillBridge API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

with open("skills/skills_list.json") as f:
    SKILLS_LIST = json.load(f)


@app.get("/api/status")
def status():
    return {"status": "SkillBridge API is running", "skills_loaded": len(SKILLS_LIST)}


@app.post("/api/parse/resume")
async def parse_resume(file: UploadFile = File(...)):
    file_bytes = io.BytesIO(await file.read())
    text = extract_text(file.filename, file_bytes)
    skills_found = extract_skills_nlp(text)

    return {
        "filename": file.filename,
        "text_length": len(text),
        "skills_found": skills_found,
        "raw_text_preview": text[:300]
    }


@app.post("/api/parse/jd")
async def parse_job_description(jd_text: str = Form(...)):
    text = jd_text.strip()
    skills_required = extract_skills_nlp(text)

    return {
        "text_length": len(text),
        "skills_required": skills_required,
        "raw_text_preview": text[:300]
    }


@app.post("/api/match")
async def match_resume_to_jd(
    resume_file: UploadFile = File(...),
    jd_text: str = Form(...)
):
    file_bytes = io.BytesIO(await resume_file.read())
    resume_text = extract_text(resume_file.filename, file_bytes)

    resume_skills = extract_skills_nlp(resume_text)
    jd_skills = extract_skills_nlp(jd_text)

    matched_skills = sorted(set(resume_skills) & set(jd_skills))
    missing_skills = sorted(set(jd_skills) - set(resume_skills))

    tfidf_result = compute_tfidf_match(resume_text, jd_text)
    semantic_result = compute_semantic_match(resume_text, jd_text)

    return {
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "tfidf_match": tfidf_result,
        "semantic_match": semantic_result
    }