
# Day 2 - Python Variables
# AI Resume Analyzer Project

candidate_name = "Rahul Sharma"
candidate_age = 22
candidate_city = "Mumbai"
experience = 1

print("===== CANDIDATE DETAILS =====")

print("Candidate Name:", candidate_name)
print("Age:", candidate_age)
print("City:", candidate_city)
print("Experience:", experience, "year")
# Step 2 - Python Data Types

name = "Rahul"
age = 22
percentage = 85.5
is_eligible = True

print("\n===== DATA TYPES =====")

print("Name:", name, type(name))
print("Age:", age, type(age))
print("Percentage:", percentage, type(percentage))
print("Eligible:", is_eligible, type(is_eligible))

# Step 3 - Python Strings

resume_text = "Python AI Deep Learning Data Analytics"

print("\n===== RESUME TEXT ANALYSIS =====")

print("Original Text:", resume_text)

# Convert to uppercase
print("Uppercase:", resume_text.upper())

# Convert to lowercase
print("Lowercase:", resume_text.lower())

# Count characters
print("Total Characters:", len(resume_text))

# Split text into words
print("Resume Words:", resume_text.split())

# Replace text
print("Updated Text:", resume_text.replace("Python", "Java"))

# Step 4 - Python Lists

skills = ["Python", "AI", "Deep Learning", "Data Analytics"]

print("Original Skills:", skills)

# Add a new skill
skills.append("Java")

# Remove a skill
skills.remove("Deep Learning")

# Display updated skills
print("Updated Skills:", skills)

# Count total skills
print("Total Skills:", len(skills))
# Step 5 - Python Dictionaries

resume = {
    "name": "Rahul Sharma",
    "age": 22,
    "education": "B.Tech Computer Science",
    "city": "Mumbai",
    "experience": 1,
    "skills": ["Python", "Machine Learning", "SQL"],
    "email": "rahul@gmail.com",
    "college": "Mumbai University"
}

# Display resume details

print("\n===== RESUME DETAILS =====")

print("Name:", resume["name"])
print("Age:", resume["age"])
print("Education:", resume["education"])
print("City:", resume["city"])
print("Experience:", resume["experience"])
print("Skills:", resume["skills"])
print("email: ", resume["email"])
print("college:", resume["college"])
# Step 6 - Python Functions

def analyze_resume(name, skills, experience):

    print("\n===== RESUME ANALYSIS =====")

    print("Candidate:", name)

    print("Total Skills:", len(skills))

    print("Experience:", experience, "years")

    if len(skills) >= 3:
        print("Skills Status: Good")

    else:
        print("Skills Status: Needs Improvement")


# Calling the function

analyze_resume(
    "Rohan Waghare",
    ["Python", "Machine Learning", "SQL", "AI"],
    0
)