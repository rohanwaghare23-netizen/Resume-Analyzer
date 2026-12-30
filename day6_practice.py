# Day 6 - PDF Resume Reading
# AI Resume Analyzer Project

import fitz

print("PyMuPDF imported successfully!")
# Day 6 - PDF Resume Reading

import fitz

# Open PDF resume
pdf_path = "sample_resumes/sample_resume.pdf"

doc = fitz.open(pdf_path)
total_pages = len(doc)

print("PDF opened successfully!")

# Extract text from PDF
resume_text = ""

for page in doc:
    resume_text += page.get_text()

print("\n===== EXTRACTED RESUME TEXT =====")
print(resume_text)

doc.close()
# Count words in resume

words = resume_text.split()

total_words = len(words)

print("\n===== RESUME STATISTICS =====")

print("Total words in resume:", total_words)
# Mini PDF Resume Analyzer

print("\n================================")
print("       PDF RESUME REPORT")
print("================================")

print("Resume File: sample_resume.pdf")

print("Total Pages:", total_pages)

print("Total Words:", total_words)

print("Resume Text Extracted: Successfully")

print("================================")