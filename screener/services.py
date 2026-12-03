"""AI integration boundary. Replace this baseline with a tested model pipeline."""
import re

def extract_keywords(text):
    return {word.lower() for word in re.findall(r"[A-Za-z][A-Za-z0-9+#.-]{1,}", text)}

def score_resume(resume, job):
    resume_terms = extract_keywords(resume.extracted_text)
    job_terms = set()
    for skill in job.required_skills or []:
        job_terms.update(extract_keywords(str(skill)))
    job_terms.update(extract_keywords(job.description))
    if not job_terms:
        return 0.0, "No job requirements were supplied; add skills or a detailed description."
    overlap = sorted(resume_terms & job_terms)
    score = round(100 * len(overlap) / max(len(job_terms), 1), 2)
    return score, "Baseline keyword overlap: " + (", ".join(overlap) if overlap else "no matching keywords found")
