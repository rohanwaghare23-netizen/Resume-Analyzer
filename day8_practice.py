# Day 8 - Resume Match Score System

import fitz

# PDF Resume Path
pdf_path = "sample_resumes/sample_resume.pdf"

# Open PDF
doc = fitz.open(pdf_path)

# Extract resume text
resume_text = ""

for page in doc:
    resume_text += page.get_text()

doc.close()

# Convert text into lowercase
clean_text = resume_text.lower()

print("PDF Resume Loaded Successfully!")
print("\n===== RESUME TEXT =====")
print(clean_text)
# Skills Database

skills_database = [
    "python",
    "java",
    "sql",
    "html",
    "css",
    "javascript",
    "machine learning",
    "data science",
    "deep learning",
    "excel",
    "communication"
]

# Detect Resume Skills

resume_skills = []

for skill in skills_database:
    if skill in clean_text:
        resume_skills.append(skill)

print("\n===== RESUME SKILLS =====")

for skill in resume_skills:
    print(skill)

print("\nTotal Resume Skills:", len(resume_skills))
# Job Description Skills

job_skills = [
    "python",
    "sql",
    "machine learning",
    "data science",
    "excel",
    "communication"
]

print("\n===== JOB REQUIRED SKILLS =====")

for skill in job_skills:
    print(skill)
    # Find Matching Skills

matching_skills = []

for skill in resume_skills:
    if skill in job_skills:
        matching_skills.append(skill)

print("\n===== MATCHING SKILLS =====")

for skill in matching_skills:
    print(skill)

print("\nTotal Matching Skills:", len(matching_skills))
# Calculate Resume Match Percentage

total_required = len(job_skills)
total_matching = len(matching_skills)

if total_required > 0:
    match_percentage = (total_matching / total_required) * 100
else:
    match_percentage = 0

print("\n===== MATCH SCORE =====")

print("Required Skills:", total_required)
print("Matching Skills:", total_matching)

print("Resume Match:", round(match_percentage, 2), "%")
# Find Missing Skills

missing_skills = []

for skill in job_skills:
    if skill not in resume_skills:
        missing_skills.append(skill)

print("\n===== MISSING SKILLS =====")

for skill in missing_skills:
    print(skill)

print("\nTotal Missing Skills:", len(missing_skills))
# Final Resume Match Report

print("\n====================================")
print("       AI RESUME MATCH REPORT")
print("====================================")

print("Candidate: Rahul Sharma")

print("\nResume Skills:", resume_skills)

print("\nMatching Skills:", matching_skills)

print("\nMissing Skills:", missing_skills)

print("\nMatch Percentage:", round(match_percentage, 2), "%")

if match_percentage >= 75:
    print("\nResult: Excellent Match")
elif match_percentage >= 50:
    print("\nResult: Good Match")
else:
    print("\nResult: Needs Improvement")

print("====================================")