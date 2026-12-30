
from modules.pdf_reader import extract_resume_text
from modules.skill_extractor import extract_skills
from modules.resume_matcher import match_resume_skills

pdf_path = "sample_resumes/sample_resume.pdf"

job_skills = [
    "python",
    "sql",
    "machine learning",
    "data science",
    "excel",
    "communication"
]

# Extract resume text
resume_text = extract_resume_text(pdf_path)

# Detect skills
resume_skills = extract_skills(resume_text)

# Match skills
matching, missing, percentage = match_resume_skills(
    resume_skills, job_skills
)

print("\n===== UPDATED RESUME ANALYZER =====")

print("\nResume Skills:", resume_skills)
print("\nMatching Skills:", matching)
print("\nMissing Skills:", missing)

print("\nMatch Percentage:", round(percentage, 2), "%")

print("\nAnalysis Completed Successfully!")
