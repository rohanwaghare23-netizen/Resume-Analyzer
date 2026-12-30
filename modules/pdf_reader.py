# PDF Reader Module
# AI Resume Analyzer Project

import fitz

def extract_resume_text(pdf_path):

    doc = fitz.open(pdf_path)

    resume_text = ""

    for page in doc:
        resume_text += page.get_text()

    doc.close()

    return resume_text