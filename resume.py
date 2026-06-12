from fastapi import APIRouter, UploadFile, File, Depends, HTTPException
from sqlalchemy.orm import Session
from app.models.database import get_db
from app.models.models import ResumeRecord
from app.services.skill_extractor import extract_skills_from_pdf_bytes, extract_skills_from_text

router = APIRouter()


@router.post("/upload", summary="Upload a PDF or plain-text resume")
async def upload_resume(file: UploadFile = File(...), db: Session = Depends(get_db)):
    content = await file.read()

    if file.filename.lower().endswith(".pdf"):
        preview, skills = extract_skills_from_pdf_bytes(content)
    else:
        text    = content.decode("utf-8", errors="ignore")
        skills  = extract_skills_from_text(text)
        preview = text[:500]

    record = ResumeRecord(
        filename=file.filename,
        extracted_skills=",".join(skills),
        raw_text_preview=preview,
    )
    db.add(record)
    db.commit()
    db.refresh(record)

    return {
        "resume_id":       record.id,
        "filename":        record.filename,
        "extracted_skills": skills,
        "skill_count":     len(skills),
        "preview":         preview[:200],
    }


@router.get("/{resume_id}", summary="Retrieve a resume by ID")
def get_resume(resume_id: int, db: Session = Depends(get_db)):
    record = db.query(ResumeRecord).filter(ResumeRecord.id == resume_id).first()
    if not record:
        raise HTTPException(status_code=404, detail="Resume not found")
    return {
        "resume_id":       record.id,
        "filename":        record.filename,
        "extracted_skills": record.extracted_skills.split(",") if record.extracted_skills else [],
        "uploaded_at":     record.uploaded_at,
    }


@router.get("/", summary="List all uploaded resumes")
def list_resumes(db: Session = Depends(get_db)):
    return [
        {
            "resume_id":   r.id,
            "filename":    r.filename,
            "skill_count": len(r.extracted_skills.split(",")) if r.extracted_skills else 0,
            "uploaded_at": r.uploaded_at,
        }
        for r in db.query(ResumeRecord).all()
    ]
