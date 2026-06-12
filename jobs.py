from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.models.database import get_db
from app.models.models import JobRole
from app.schemas.schemas import JobRoleCreate, JobRoleOut

router = APIRouter()

SEED_JOBS = [
    {
        "title": "Python Developer",
        "category": "Software Engineering",
        "required_skills":  "python,sql,rest,api,git,debugging,problem solving,oop",
        "preferred_skills": "fastapi,django,flask,docker,aws",
        "description":      "Design, develop, and maintain Python-based applications and services.",
        "experience_level": "Entry Level",
    },
    {
        "title": "Application Support Engineer",
        "category": "Support Engineering",
        "required_skills":  "python,sql,debugging,problem solving,sdlc,rest,api",
        "preferred_skills": "linux,git,agile,dbms",
        "description":      "Troubleshoot and debug production issues; conduct root-cause analysis.",
        "experience_level": "Entry Level",
    },
    {
        "title": "Backend Developer",
        "category": "Software Engineering",
        "required_skills":  "python,sql,rest,api,oop,git,agile",
        "preferred_skills": "fastapi,postgresql,docker,aws,debugging",
        "description":      "Build scalable backend services and REST APIs.",
        "experience_level": "Entry Level",
    },
    {
        "title": "Data Analyst",
        "category": "Data",
        "required_skills":  "python,sql,data analysis,problem solving,dbms",
        "preferred_skills": "pandas,numpy,machine learning,data science",
        "description":      "Analyse data and generate insights to support business decisions.",
        "experience_level": "Entry Level",
    },
    {
        "title": "Cloud Support Associate",
        "category": "Cloud",
        "required_skills":  "python,sql,debugging,linux,problem solving,sdlc",
        "preferred_skills": "aws,azure,docker,git,agile",
        "description":      "Support cloud-based applications, troubleshoot and resolve incidents.",
        "experience_level": "Entry Level",
    },
    {
        "title": "Full Stack Developer",
        "category": "Software Engineering",
        "required_skills":  "python,html,css,sql,rest,api,git,oop",
        "preferred_skills": "javascript,react,fastapi,agile,debugging",
        "description":      "Develop both frontend and backend components of web applications.",
        "experience_level": "Entry Level",
    },
    {
        "title": "DevOps Engineer",
        "category": "DevOps",
        "required_skills":  "python,linux,git,sdlc,debugging,problem solving",
        "preferred_skills": "docker,kubernetes,aws,ci/cd,bash",
        "description":      "Automate, deploy, and monitor software delivery pipelines.",
        "experience_level": "Entry Level",
    },
    {
        "title": "AI/ML Engineer",
        "category": "Artificial Intelligence",
        "required_skills":  "python,machine learning,data analysis,oop,problem solving",
        "preferred_skills": "deep learning,tensorflow,pytorch,sql,ai",
        "description":      "Build and deploy machine learning models and AI-powered features.",
        "experience_level": "Entry Level",
    },
]


@router.post("/seed", summary="Seed the database with default job roles")
def seed_jobs(db: Session = Depends(get_db)):
    existing = db.query(JobRole).count()
    if existing >= len(SEED_JOBS):
        return {"message": f"Database already contains {existing} job roles."}
    for job in SEED_JOBS:
        db.add(JobRole(**job))
    db.commit()
    return {"message": f"Successfully seeded {len(SEED_JOBS)} job roles."}


@router.get("/", response_model=list[JobRoleOut], summary="List all job roles")
def list_jobs(db: Session = Depends(get_db)):
    return db.query(JobRole).all()


@router.get("/{job_id}", response_model=JobRoleOut, summary="Get a job role by ID")
def get_job(job_id: int, db: Session = Depends(get_db)):
    job = db.query(JobRole).filter(JobRole.id == job_id).first()
    if not job:
        raise HTTPException(status_code=404, detail="Job role not found")
    return job


@router.post("/", response_model=JobRoleOut, summary="Add a custom job role")
def create_job(job: JobRoleCreate, db: Session = Depends(get_db)):
    record = JobRole(**job.dict())
    db.add(record)
    db.commit()
    db.refresh(record)
    return record
