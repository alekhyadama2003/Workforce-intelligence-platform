from typing import List, Tuple


def classify_profile(score: float) -> str:
    if score >= 80:   return "Strong Match"
    if score >= 60:   return "Good Match"
    if score >= 40:   return "Partial Match"
    return "Needs Development"


def generate_recommendation(classification: str, missing: List[str]) -> str:
    top = ", ".join(missing[:3]) if missing else "none identified"
    messages = {
        "Strong Match":       f"Excellent fit — apply confidently. Consider deepening expertise in: {top}.",
        "Good Match":         f"Strong candidate. Close skill gaps in {top} to maximise your chances.",
        "Partial Match":      f"You meet core requirements. Prioritise learning {top} through projects or certifications.",
        "Needs Development":  f"Build foundational skills in {top}. Internships and personal projects are great starting points.",
    }
    return messages.get(classification, "Keep developing your skills and apply broadly.")


def calculate_match(
    candidate_skills: List[str],
    required_skills:  List[str],
    preferred_skills: List[str],
) -> Tuple[float, List[str], List[str]]:
    """
    Weighted scoring:  required skills → 70 %,  preferred skills → 30 %
    Returns: (score, matched_skills, missing_skills)
    """
    candidate_lower  = {s.lower() for s in candidate_skills}
    required_lower   = [s.lower().strip() for s in required_skills  if s.strip()]
    preferred_lower  = [s.lower().strip() for s in preferred_skills if s.strip()]

    matched_req  = [s for s in required_lower  if s in candidate_lower]
    matched_pref = [s for s in preferred_lower if s in candidate_lower]
    missing      = [s for s in required_lower  if s not in candidate_lower]

    req_score  = (len(matched_req)  / len(required_lower)  * 70) if required_lower  else 70
    pref_score = (len(matched_pref) / len(preferred_lower) * 30) if preferred_lower else 30
    score      = round(req_score + pref_score, 1)

    return score, list(set(matched_req + matched_pref)), missing
