import re
from typing import List, Tuple

SKILL_KEYWORDS = [
    # Languages
    "python", "java", "javascript", "typescript", "c++", "c#", "go", "rust",
    "kotlin", "swift", "php", "ruby", "scala", "r", "matlab",
    # Web
    "html", "css", "html5", "css3", "react", "angular", "vue",
    "django", "flask", "fastapi", "spring", "nodejs", "express",
    # Databases
    "sql", "mysql", "postgresql", "sqlite", "mongodb", "redis",
    "elasticsearch", "oracle", "dbms", "database",
    # Cloud & DevOps
    "aws", "azure", "gcp", "docker", "kubernetes", "terraform",
    "jenkins", "ci/cd", "linux", "bash", "git", "github",
    # AI / Data
    "machine learning", "deep learning", "nlp", "tensorflow", "pytorch",
    "scikit-learn", "pandas", "numpy", "data analysis", "data science",
    "artificial intelligence", "ai", "ml",
    # APIs & Architecture
    "rest", "restful", "api", "graphql", "microservices",
    # Practices
    "agile", "scrum", "sdlc", "oop", "data structures", "algorithms",
    "debugging", "problem solving", "testing", "devops",
]


def extract_skills_from_text(text: str) -> List[str]:
    text_lower = text.lower()
    found = set()
    for skill in SKILL_KEYWORDS:
        if re.search(r'\b' + re.escape(skill) + r'\b', text_lower):
            found.add(skill.upper() if len(skill) <= 3 else skill.title())
    return sorted(found)


def extract_skills_from_pdf_bytes(pdf_bytes: bytes) -> Tuple[str, List[str]]:
    try:
        import pypdf, io
        reader = pypdf.PdfReader(io.BytesIO(pdf_bytes))
        text = " ".join(page.extract_text() or "" for page in reader.pages)
    except Exception:
        text = pdf_bytes.decode("utf-8", errors="ignore")

    skills  = extract_skills_from_text(text)
    preview = text[:500].strip()
    return preview, skills
