<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=12,20,24&height=220&section=header&text=Workforce%20Intelligence%20Platform&fontSize=42&fontColor=fff&animation=twinkling&fontAlignY=38&desc=Resume%20Analysis%20%7C%20Skill-Gap%20Detection%20%7C%20Job-Role%20Matching&descAlignY=58&descSize=17" width="100%"/>

<br/>

<!-- ── Status Badges ── -->
[![Backend MVP](https://img.shields.io/badge/Backend_MVP-Completed-2ECC71?style=for-the-badge&logo=checkmarx&logoColor=white)]()
[![Frontend](https://img.shields.io/badge/Frontend-In_Progress-F39C12?style=for-the-badge&logo=html5&logoColor=white)]()
[![License](https://img.shields.io/badge/License-MIT-blue?style=for-the-badge)]()

<br/>

> **Workforce Intelligence Platform** — bridging the gap between candidate capabilities and workforce demands through intelligent resume analysis, skill-gap detection, and personalized career recommendations.

<br/>

[![LinkedIn](https://img.shields.io/badge/LinkedIn-Alekhya%20Dama-0077B5?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/alekhya5/)
[![GitHub](https://img.shields.io/badge/GitHub-alekhyadama2003-181717?style=flat-square&logo=github&logoColor=white)](https://github.com/alekhyadama2003)

</div>

---

## 🌐 About the Platform

The **Workforce Intelligence Platform** is designed to help individuals understand how their skills align with industry job roles.

It analyzes resumes, extracts technical skills, compares them against job requirements, calculates job-match scores, and identifies skill gaps — delivering **personalized career recommendations** powered by intelligent backend analysis.

> Built to bridge the gap between candidate capabilities and modern workforce demands using Python and FastAPI.

---

## 🛠️ Tech Stack

<div align="center">

<!-- ── Language ── -->
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)

<!-- ── Framework ── -->
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)

<!-- ── Database ── -->
![SQL](https://img.shields.io/badge/SQL-F29111?style=for-the-badge&logo=sqlite&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-D71F00?style=for-the-badge&logo=sqlalchemy&logoColor=white)

<!-- ── API ── -->
![REST API](https://img.shields.io/badge/REST_API-FF6B6B?style=for-the-badge&logo=postman&logoColor=white)

<!-- ── Data Validation ── -->
![Pydantic](https://img.shields.io/badge/Pydantic-E92063?style=for-the-badge&logo=pydantic&logoColor=white)

<!-- ── PDF ── -->
![pypdf](https://img.shields.io/badge/pypdf-3776AB?style=for-the-badge&logo=python&logoColor=white)

<!-- ── Version Control ── -->
![Git](https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)

<!-- ── Future ── -->
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![CSS3](https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white)
![AWS](https://img.shields.io/badge/AWS-232F3E?style=for-the-badge&logo=amazonaws&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)

</div>

---

## ✨ Current Features

<table>
<tr>
<td width="50%">

**📄 Resume Upload & Processing**
- Upload PDF or plain-text resumes
- Automatic skill keyword extraction
- Instant skill inventory generation
- Resume storage with database tracking

</td>
<td width="50%">

**🎯 Job-Role Matching Engine**
- Compare candidate skills vs job requirements
- Weighted match score calculation (70/30)
- Profile classification system
- Top-3 best-fit role recommendations

</td>
</tr>
<tr>
<td width="50%">

**📊 Skill-Gap Identification**
- Identify missing skills per job role
- Cross-role gap aggregation
- Priority learning recommendations
- Targeted gap reports per role

</td>
<td width="50%">

**💡 Career Recommendation Generation**
- Role-specific personalised advice
- Competency benchmarking
- Actionable next steps
- Database-driven job management

</td>
</tr>
</table>

---

## 🗂️ Project Structure

```
workforce-intelligence-platform/
│
├── main.py                          # FastAPI application entry point
├── requirements.txt                 # Python dependencies
├── .gitignore
│
└── app/
    ├── routers/
    │   ├── resume.py                # Resume upload & retrieval APIs
    │   ├── jobs.py                  # Job role management & seed data
    │   └── match.py                 # Matching engine & gap-report APIs
    │
    ├── models/
    │   ├── database.py              # SQLAlchemy engine & session
    │   └── models.py                # ORM table definitions
    │
    ├── schemas/
    │   └── schemas.py               # Pydantic request/response schemas
    │
    └── services/
        ├── skill_extractor.py       # Resume skill extraction logic
        └── matcher.py               # Match scoring algorithm
```

---

## 🚀 Getting Started

### 1 · Clone the Repository
```bash
git clone https://github.com/alekhyadama2003/workforce-intelligence-platform.git
cd workforce-intelligence-platform
```

### 2 · Create a Virtual Environment
```bash
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
```

### 3 · Install Dependencies
```bash
pip install -r requirements.txt
```

### 4 · Start the Server
```bash
uvicorn main:app --reload
```

### 5 · Open Interactive API Docs
```
http://127.0.0.1:8000/docs
```

---

## 📡 REST API Endpoints

| Method | Endpoint | Description |
|:------:|----------|-------------|
| `GET`  | `/` | Platform health check |
| `POST` | `/resume/upload` | Upload a PDF or text resume |
| `GET`  | `/resume/{id}` | Get resume details by ID |
| `GET`  | `/resume/` | List all uploaded resumes |
| `POST` | `/jobs/seed` | Seed default job roles into database |
| `GET`  | `/jobs/` | List all available job roles |
| `GET`  | `/jobs/{id}` | Get a specific job role |
| `POST` | `/jobs/` | Add a custom job role |
| `GET`  | `/match/{resume_id}` | Full match report across all roles |
| `GET`  | `/match/{resume_id}/gap-report?job_id=` | Skill-gap report for one role |

---

## 🔄 Platform Workflow

```
📄  Upload Resume
        ↓
🧠  Extract Skills          ← keyword matching across 50+ tech skills
        ↓
🗃️  Load Job Roles          ← POST /jobs/seed  (8 roles included)
        ↓
⚙️  Run Matching Engine     ← 70% required skills + 30% preferred skills
        ↓
📊  Match Scores + Profile Classification
        ↓
💡  Skill Gap Report + Career Recommendation
```

---

## 📈 Match Score System

| Score | Classification | What It Means |
|:-----:|:-------------:|---------------|
| 80 – 100 % | 🟢 **Strong Match** | Apply confidently |
| 60 – 79 %  | 🔵 **Good Match** | Minor gaps to close |
| 40 – 59 %  | 🟡 **Partial Match** | Focused learning needed |
| 0 – 39 %   | 🔴 **Needs Development** | Build core skills first |

---

## 🗓️ Development Journey *(Day 1 → Day 4)*

<table>
<tr><th align="center">Day</th><th>What Was Built</th></tr>
<tr>
  <td align="center">🗓️<br/><b>Day 1</b></td>
  <td>Planned project architecture and feature roadmap · Initialized Git repository and development environment · Set up backend project structure · Installed required dependencies</td>
</tr>
<tr>
  <td align="center">🗓️<br/><b>Day 2</b></td>
  <td>Developed FastAPI backend · Created initial REST API endpoints · Implemented resume upload functionality · Configured application modules and routing</td>
</tr>
<tr>
  <td align="center">🗓️<br/><b>Day 3</b></td>
  <td>Built resume processing workflow · Developed skill extraction logic · Implemented skill analysis functionality · Tested APIs using Swagger documentation</td>
</tr>
<tr>
  <td align="center">🗓️<br/><b>Day 4</b></td>
  <td>Designed job-role database structure · Added job datasets and data seeding · Developed job matching algorithm · Implemented match score calculation · Built profile classification system · Added skill-gap analysis · Generated career recommendations · Tested complete workflow end-to-end</td>
</tr>
</table>

### Current Status
- ✅ Backend MVP completed and functional
- 🔄 Frontend dashboard under development
- ⏳ Deployment pending

---

## 🔮 Future Enhancements

- [ ] 🖥️ Interactive frontend dashboard (HTML / CSS)
- [ ] 🔐 User authentication & session management
- [ ] ☁️ Cloud deployment (AWS / Azure)
- [ ] 📚 Learning path recommendations
- [ ] 📊 Advanced workforce analytics
- [ ] 🤖 AI-powered career guidance

---

## 👩‍💻 Developer

<div align="center">

**Alekhya Dama**
*B.Tech Computer Science & Engineering · Lovely Professional University*

[![LinkedIn](https://img.shields.io/badge/Connect-LinkedIn-0077B5?style=for-the-badge&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/alekhya5/)
[![GitHub](https://img.shields.io/badge/Follow-GitHub-181717?style=for-the-badge&logo=github&logoColor=white)](https://github.com/alekhyadama2003)

</div>

---

<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=12,20,24&height=120&section=footer" width="100%"/>

*Built with Python · FastAPI · SQL · REST APIs*

</div>
