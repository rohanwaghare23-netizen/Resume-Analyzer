# Day 5 - Resume Skill Matching
# AI Resume Analyzer Project

# Candidate Resume Skills

resume_skills = [
    "python",
    "java",
    "sql",
    "html",
    "machine learning"
]

print("===== CANDIDATE RESUME SKILLS =====")

for skill in resume_skills:
    print(skill)
    # Required Skills from Job Description

job_skills = [
    "python",
    "sql",
    "machine learning",
    "data science",
    "communication",
    "excel"
]

print("\n===== JOB DESCRIPTION SKILLS =====")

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
# Find Missing Skills

missing_skills = []

for skill in job_skills:
    if skill not in resume_skills:
        missing_skills.append(skill)

print("\n===== MISSING SKILLS =====")

for skill in missing_skills:
    print(skill)

print("\nTotal Missing Skills:", len(missing_skills))
# Calculate Skill Match Percentage

total_required_skills = len(job_skills)
total_matching_skills = len(matching_skills)

match_percentage = (
    total_matching_skills / total_required_skills
) * 100

print("\n===== RESUME MATCH RESULT =====")

print("Required Skills:", total_required_skills)
print("Matching Skills:", total_matching_skills)

print("Match Percentage:", round(match_percentage, 2), "%")
# Final Resume Matching Report

print("\n================================")
print("       RESUME MATCHING REPORT")
print("================================")

print("Candidate: Rahul Sharma")

print("Matching Skills:", matching_skills)

print("Missing Skills:", missing_skills)

print("Match Percentage:", round(match_percentage, 2), "%")

if match_percentage >= 75:
    print("Result: Excellent Match")
elif match_percentage >= 50:
    print("Result: Good Match")
else:
    print("Result: Needs Improvement")

print("================================")