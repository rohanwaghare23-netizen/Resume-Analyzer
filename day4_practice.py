
# Day 4 - Text Processing
# AI Resume Analyzer Project

import re

resume_text = """
Rahul Sharma
Python Developer
Skills: Python, SQL, Machine Learning,
Data Science, HTML and Java.
Experience: 1 year.
"""

print("===== ORIGINAL RESUME TEXT =====")
print(resume_text)

# Convert text into lowercase
clean_text = resume_text.lower()

print("\n===== LOWERCASE TEXT =====")
print(clean_text)
# Remove punctuation and special characters
clean_text = re.sub(r"[^\w\s]", "", clean_text)

print("\n===== TEXT WITHOUT PUNCTUATION =====")
print(clean_text)
# Tokenization - split text into words
words = clean_text.split()

print("\n===== TOKENIZED WORDS =====")
print(words)

print("\n===== TOTAL WORDS =====")
print(len(words))
# Remove stop words

stop_words = ["and", "the", "is", "a", "in", "of", "to"]

filtered_words = []

for word in words:
    if word not in stop_words:
        filtered_words.append(word)

print("\n===== TEXT WITHOUT STOP WORDS =====")
print(filtered_words)

print("\n===== WORD COUNT AFTER REMOVAL =====")
print(len(filtered_words))
# Skill Extraction

required_skills = [
    "python",
    "java",
    "sql",
    "machine",
    "learning",
    "data",
    "science",
    "html"
]

found_skills = []

for skill in required_skills:
    if skill in filtered_words:
        found_skills.append(skill)

print("\n===== SKILLS FOUND =====")
print(found_skills)

print("\n===== TOTAL SKILLS FOUND =====")
print(len(found_skills))
# Mini Resume Text Analyzer

def analyze_resume():
    print("\n===== RESUME ANALYSIS REPORT =====")

    print("Candidate Name: Rahul Sharma")

    print("Total Words:", len(words))

    print("Skills Found:", found_skills)

    print("Total Skills:", len(found_skills))

    if len(found_skills) >= 5:
        print("Resume Status: Good")
    else:
        print("Resume Status: Needs Improvement")


analyze_resume()