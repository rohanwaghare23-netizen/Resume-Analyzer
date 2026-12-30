
# Day 13 - Weighted Resume Scoring Test

from modules.weighted_scorer import calculate_weighted_score

# Skills detected in resume
resume_skills = [
    "python",
    "sql",
    "excel"
]

# Job skill importance
job_skill_weights = {
    "python": 30,
    "machine learning": 25,
    "sql": 20,
    "data science": 15,
    "excel": 5,
    "communication": 5
}

# Calculate weighted score
score, matching, missing = calculate_weighted_score(
    resume_skills,
    job_skill_weights
)

# Display results
print("===== WEIGHTED RESUME SCORE =====")

print("\nMatching Skills:", matching)

print("\nMissing Skills:", missing)

print("\nWeighted Match Score:", round(score, 2), "%")
