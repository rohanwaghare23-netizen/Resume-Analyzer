
# Weighted Resume Scoring Module

def calculate_weighted_score(resume_skills, job_skill_weights):

    total_weight = sum(job_skill_weights.values())

    matched_weight = 0

    matched_skills = []
    missing_skills = []

    for skill, weight in job_skill_weights.items():

        if skill in resume_skills:
            matched_weight += weight
            matched_skills.append(skill)

        else:
            missing_skills.append(skill)

    if total_weight > 0:
        score = (matched_weight / total_weight) * 100
    else:
        score = 0

    return score, matched_skills, missing_skills
