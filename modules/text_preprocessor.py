
# Text Preprocessing Module
# AI Resume Analyzer Project

import re

def clean_text(text):

    # Convert text to lowercase
    text = text.lower()

    # Remove special characters and punctuation
    text = re.sub(r"[^a-z0-9\s]", " ", text)

    # Remove extra spaces
    text = re.sub(r"\s+", " ", text)

    return text.strip()


# Test the function
if __name__ == "__main__":

    sample_text = """
    Rahul Sharma is a Python Developer!
    Skills: Python, SQL, Machine Learning.
    """

    cleaned_text = clean_text(sample_text)

    print("Original Text:")
    print(sample_text)

    print("\nCleaned Text:")
    print(cleaned_text)
#python -m modules.text_preprocessor