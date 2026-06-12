from sqlalchemy import Column, Integer, String, Float, Text, DateTime
from sqlalchemy.sql import func
from app.models.database import Base


class JobRole(Base):
    __tablename__ = "job_roles"

    id               = Column(Integer, primary_key=True, index=True)
    title            = Column(String(200), nullable=False)
    category         = Column(String(100))
    required_skills  = Column(Text)   # comma-separated
    preferred_skills = Column(Text)   # comma-separated
    description      = Column(Text)
    experience_level = Column(String(50))
    created_at       = Column(DateTime(timezone=True), server_default=func.now())


class ResumeRecord(Base):
    __tablename__ = "resume_records"

    id                 = Column(Integer, primary_key=True, index=True)
    filename           = Column(String(300))
    extracted_skills   = Column(Text)   # comma-separated
    raw_text_preview   = Column(Text)
    uploaded_at        = Column(DateTime(timezone=True), server_default=func.now())


class MatchResult(Base):
    __tablename__ = "match_results"

    id                   = Column(Integer, primary_key=True, index=True)
    resume_id            = Column(Integer)
    job_role_id          = Column(Integer)
    match_score          = Column(Float)
    matched_skills       = Column(Text)
    missing_skills       = Column(Text)
    profile_classification = Column(String(100))
    created_at           = Column(DateTime(timezone=True), server_default=func.now())
