
# Day 3 - Pandas Practice
# AI Resume Analyzer Project

import pandas as pd

print("===== DAY 3: PANDAS =====")

print("Pandas imported successfully!")

# Step 4 - Create Resume Data

import pandas as pd

data = {
    "Name": ["Rahul", "Amit", "Priya", "Sneha", "Rohan"],
    "Age": [22, 23, 21, 24, 22],
    "Skills": ["Python", "Java", "Python ML", "SQL", "Python AI"],
    "Experience": [1, 2, 0, 3, 1]
}

# Create DataFrame
df = pd.DataFrame(data)

# Display complete data
print("\n===== RESUME DATA =====")
print(df)
print(df.head(2))
print(df.shape)
print(df.columns)

# Step 5 - Read CSV File

import pandas as pd

df = pd.read_csv("resumes.csv")

print("\n===== CANDIDATE DATA FROM CSV =====")

print(df)

# Step 6 - Filter Candidate Data

import pandas as pd

df = pd.read_csv("resumes.csv")

# Find candidates with Python skills
print("\n===== PYTHON CANDIDATES =====")

python_candidates = df[df["Skills"].str.contains("Python", case=False)]

print(python_candidates)


# Find candidates with more than 1 year experience
print("\n===== EXPERIENCED CANDIDATES =====")

experienced = df[df["Experience"] > 1]

print(experienced)


# Find candidates aged 22 or above
print("\n===== CANDIDATES AGE 22+ =====")

age_candidates = df[df["Age"] >= 22]

print(age_candidates)

# Step 7 - Sorting Candidate Data

import pandas as pd

df = pd.read_csv("resumes.csv")

# Sort by experience (highest first)
sorted_candidates = df.sort_values(
    by="Experience",
    ascending=True
)

print("\n===== CANDIDATES BY EXPERIENCE =====")
print(sorted_candidates)

# Calculate average experience
average = df["Experience"].mean()

print("\nAverage Experience:", average)

# Find maximum experience
maximum = df["Experience"].max()

print("Maximum Experience:", maximum)

# Find minimum experience
minimum = df["Experience"].min()

print("Minimum Experience:", minimum)
import pandas as pd

df = pd.read_csv("resumes.csv")

print("===== RESUME DATA ANALYZER =====")

# Total candidates
print("Total Candidates:", len(df))

# Python candidates
python_candidates = df[df["Skills"].str.contains("Python", case=False)]

print("\nCandidates with Python Skills:")
print(python_candidates)

# Most experienced candidate
top_candidate = df.loc[df["Experience"].idxmax()]

print("\nMost Experienced Candidate:")
print(top_candidate)

# Average experience
print("\nAverage Experience:", df["Experience"].mean())