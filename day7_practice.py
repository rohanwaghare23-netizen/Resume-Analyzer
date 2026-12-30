# Day 7 - Automatic Skill Extraction
# AI Resume Analyzer Project

import fitz
import re

# PDF Resume Path
pdf_path = "sample_resumes/sample_resume.pdf"

# Open PDF
doc = fitz.open(pdf_path)

# Extract Resume Text
resume_text = ""

for page in doc:
    resume_text += page.get_text()

doc.close()

print("===== EXTRACTED RESUME TEXT =====")
print(resume_text)
# Convert resume text into lowercase

clean_text = resume_text.lower()

print("\n===== LOWERCASE RESUME TEXT =====")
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

print("\n===== SKILLS DATABASE =====")

for skill in skills_database:
    print(skill)
    # Automatic Skill Detection

found_skills = []

for skill in skills_database:
    if skill in clean_text:
        found_skills.append(skill)

print("\n===== SKILLS DETECTED IN RESUME =====")

for skill in found_skills:
    print(skill)

print("\nTotal Skills Found:", len(found_skills))
# Final Resume Analysis Report

print("\n====================================")
print("       AI RESUME ANALYSIS REPORT")
print("====================================")

print("Candidate Name: Rahul Sharma")

print("\nDetected Skills:")

for skill in found_skills:
    print("-", skill)

print("\nTotal Skills Found:", len(found_skills))

if len(found_skills) >= 5:
    print("\nResume Status: Good")
else:
    print("\nResume Status: Needs Improvement")

print("====================================")