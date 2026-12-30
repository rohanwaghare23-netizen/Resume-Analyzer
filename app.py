
import streamlit as st

from modules.pdf_reader import extract_resume_text
from modules.skill_extractor import extract_skills
from modules.weighted_scorer import calculate_weighted_score


# =====================================
# PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)


# =====================================
# SIDEBAR NAVIGATION
# =====================================

st.sidebar.title("📄 Resume Analyzer")
st.sidebar.write("AI-Powered Resume Screening")

page = st.sidebar.radio(
    "Navigation",
    ["Home", "About Project"]
)

st.sidebar.divider()

st.sidebar.info(
    "Upload your resume and compare it with job requirements."
)


# =====================================
# ABOUT PROJECT PAGE
# =====================================

if page == "About Project":

    st.title("ℹ️ About AI Resume Analyzer")

    st.write(
        "AI Resume Analyzer is a Python-based application "
        "that analyzes PDF resumes and compares candidate "
        "skills with job requirements."
    )

    st.subheader("Main Features")

    st.write("📄 PDF Resume Upload")
    st.write("🔍 Automatic Skill Extraction")
    st.write("📊 Weighted Resume Scoring")
    st.write("✅ Matching Skills Detection")
    st.write("❌ Missing Skills Detection")
    st.write("📥 Downloadable Analysis Report")

    st.subheader("Technologies Used")

    st.write("- Python")
    st.write("- Streamlit")
    st.write("- Natural Language Processing")
    st.write("- Regular Expressions")
    st.write("- PyMuPDF")

    st.info("Developed as an AI & Machine Learning project.")

    st.stop()


# =====================================
# HOME PAGE
# =====================================

st.title("📄 AI Resume Analyzer")

st.write(
    "Analyze your resume against job requirements "
    "using weighted skill matching."
)

st.divider()


# =====================================
# RESUME UPLOAD
# =====================================

st.subheader("1. Upload Your Resume")

uploaded_file = st.file_uploader(
    "Choose your resume PDF",
    type=["pdf"]
)


# =====================================
# JOB DESCRIPTION
# =====================================

st.subheader("2. Enter Job Description")

job_description = st.text_area(
    "Paste the job description here",
    height=200,
    placeholder="Enter required skills and job responsibilities..."
)


# =====================================
# SKILL WEIGHTS
# =====================================

skill_weights = {
    "python": 30,
    "machine learning": 25,
    "sql": 20,
    "data science": 15,
    "excel": 5,
    "communication": 5
}


# =====================================
# ANALYZE RESUME
# =====================================

if st.button("🚀 Analyze Resume", use_container_width=True):

    if uploaded_file is None:

        st.warning("Please upload your resume PDF.")

    elif not job_description.strip():

        st.warning("Please enter a job description.")

    else:

        try:

            with st.spinner("Analyzing your resume..."):

                # Extract resume text
                resume_text = extract_resume_text(
                    uploaded_file.getvalue()
                ) if False else None

                # Save uploaded PDF temporarily
                with open("uploaded_resume.pdf", "wb") as file:
                    file.write(uploaded_file.getbuffer())

                # Read PDF
                resume_text = extract_resume_text(
                    "uploaded_resume.pdf"
                )

                # Extract skills
                resume_skills = extract_skills(resume_text)

                job_skills = extract_skills(job_description)

                # Select job skills with configured weights
                job_skill_weights = {
                    skill: weight
                    for skill, weight in skill_weights.items()
                    if skill in job_skills
                }

                # Calculate weighted score
                percentage, matching, missing = calculate_weighted_score(
                    resume_skills,
                    job_skill_weights
                )

                # Save results
                st.session_state["results"] = {
                    "matching": matching,
                    "missing": missing,
                    "resume_skills": resume_skills,
                    "percentage": percentage
                }

        except Exception as error:

            st.error(f"An error occurred: {error}")


# =====================================
# DISPLAY RESULTS
# =====================================

if "results" in st.session_state:

    results = st.session_state["results"]

    matching = results["matching"]
    missing = results["missing"]
    resume_skills = results["resume_skills"]
    percentage = results["percentage"]

    st.divider()

    st.success("Resume Analysis Completed!")

    st.header("📊 Resume Analysis Dashboard")

    # Match percentage
    st.subheader("Resume Match Score")

    st.metric(
        "Weighted Match Score",
        f"{percentage:.2f}%"
    )

    st.progress(percentage / 100)

    # Match status
    if percentage >= 80:

        st.success("🌟 Strong Match - Excellent Resume!")

    elif percentage >= 60:

        st.info("👍 Good Match - Your Resume is a good fit.")

    elif percentage >= 40:

        st.warning("⚠️ Average Match - Improve your skills.")

    else:

        st.error("❌ Low Match - More relevant skills required.")

    st.divider()

    # Skills summary
    st.subheader("Skills Summary")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Matching Skills", len(matching))

    with col2:
        st.metric("Missing Skills", len(missing))

    st.divider()

    # Matching skills
    st.subheader("✅ Matching Skills")

    if matching:

        for skill in matching:
            st.write("🟢", skill)

    else:

        st.write("No matching skills found.")

    # Missing skills
    st.subheader("❌ Missing Skills")

    if missing:

        for skill in missing:
            st.write("🔴", skill)

    else:

        st.write("No missing skills!")

    st.divider()

    # Resume skills
    st.subheader("📄 Extracted Resume Skills")

    st.write(resume_skills)

    # Download report
    report = f"""
AI RESUME ANALYZER REPORT

Weighted Resume Match Score: {percentage:.2f}%

Matching Skills:
{', '.join(matching)}

Missing Skills:
{', '.join(missing)}

Extracted Resume Skills:
{', '.join(resume_skills)}

Analysis Completed Successfully!
"""

    st.download_button(
        label="📥 Download Analysis Report",
        data=report,
        file_name="Resume_Analysis_Report.txt",
        mime="text/plain",
        use_container_width=True
    )


# =====================================
# FOOTER
# =====================================

st.divider()

st.caption(
    "AI Resume Analyzer | Python + Streamlit | Day 14"
)


#python -m streamlit run app.py