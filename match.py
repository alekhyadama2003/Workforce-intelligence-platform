from collections import Counter
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.models.database import get_db
from app.models.models import ResumeRecord, JobRole, MatchResult
from app.services.matcher import calculate_match, classify_profile, generate_recommendation

router = APIRouter()


@router.get("/{resume_id}", summary="Match a resume against all job roles")
def match_resume(resume_id: int, db: Session = Depends(get_db)):
    resume = db.query(ResumeRecord).filter(ResumeRecord.id == resume_id).first()
    if not resume:
        raise HTTPException(status_code=404, detail="Resume not found")

    candidate_skills = resume.extracted_skills.split(",") if resume.extracted_skills else []
    jobs = db.query(JobRole).all()
    if not jobs:
        raise HTTPException(
            status_code=404,
            detail="No job roles found. Run POST /jobs/seed first."
        )

    results = []
    for job in jobs:
        required  = job.required_skills.split(",")  if job.required_skills  else []
        preferred = job.preferred_skills.split(",") if job.preferred_skills else []
        score, matched, missing = calculate_match(candidate_skills, required, preferred)
        classification   = classify_profile(score)
        recommendation   = generate_recommendation(classification, missing)

        db.add(MatchResult(
            resume_id=resume_id,
            job_role_id=job.id,
            match_score=score,
            matched_skills=",".join(matched),
            missing_skills=",".join(missing),
            profile_classification=classification,
        ))

        results.append({
            "job_id":          job.id,
            "job_title":       job.title,
            "category":        job.category,
            "match_score":     score,
            "classification":  classification,
            "matched_skills":  matched,
            "missing_skills":  missing,
            "recommendation":  recommendation,
        })

    db.commit()
    results.sort(key=lambda x: x["match_score"], reverse=True)

    all_missing = [s for r in results for s in r["missing_skills"]]
    top_missing = [s for s, _ in Counter(all_missing).most_common(5)]

    return {
        "resume_id":                   resume_id,
        "candidate_skills":            candidate_skills,
        "skill_count":                 len(candidate_skills),
        "top_job_matches":             results[:3],
        "all_matches":                 results,
        "recommended_skills_to_learn": top_missing,
        "overall_profile":             results[0]["classification"] if results else "Unknown",
    }


@router.get("/{resume_id}/gap-report", summary="Skill-gap report against a specific job role")
def skill_gap_report(resume_id: int, job_id: int, db: Session = Depends(get_db)):
    resume = db.query(ResumeRecord).filter(ResumeRecord.id == resume_id).first()
    job    = db.query(JobRole).filter(JobRole.id == job_id).first()
    if not resume or not job:
        raise HTTPException(status_code=404, detail="Resume or Job role not found")

    candidate_skills = resume.extracted_skills.split(",") if resume.extracted_skills else []
    required  = job.required_skills.split(",")  if job.required_skills  else []
    preferred = job.preferred_skills.split(",") if job.preferred_skills else []

    score, matched, missing = calculate_match(candidate_skills, required, preferred)
    classification = classify_profile(score)

    return {
        "resume_id":       resume_id,
        "job_title":       job.title,
        "match_score":     score,
        "classification":  classification,
        "you_have":        matched,
        "you_need":        missing,
        "recommendation":  generate_recommendation(classification, missing),
    }
