
# Resume Matcher Module
# AI Resume Analyzer Project

def match_resume_skills(resume_skills, job_skills):

    matching_skills = []
    missing_skills = []

    for skill in job_skills:

        if skill in resume_skills:
            matching_skills.append(skill)
        else:
            missing_skills.append(skill)

    total_skills = len(job_skills)

    if total_skills > 0:
        match_percentage = (len(matching_skills) / total_skills) * 100
    else:
        match_percentage = 0

    return matching_skills, missing_skills, match_percentage
