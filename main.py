from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routers import resume, jobs, match
from app.models.database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Workforce Intelligence Platform",
    description=(
        "A platform to help individuals understand how their skills align with industry job roles. "
        "Analyzes resumes, extracts technical skills, compares them against job requirements, "
        "calculates job-match scores, and identifies skill gaps to provide personalized career recommendations."
    ),
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(resume.router, prefix="/resume", tags=["Resume"])
app.include_router(jobs.router,   prefix="/jobs",   tags=["Jobs"])
app.include_router(match.router,  prefix="/match",  tags=["Match"])


@app.get("/", tags=["Health"])
def root():
    return {
        "platform": "Workforce Intelligence Platform",
        "status":   "running",
        "version":  "1.0.0",
        "docs":     "/docs",
    }
