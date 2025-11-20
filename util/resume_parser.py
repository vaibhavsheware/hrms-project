# resume_parser.py

import re
import pdfplumber
from docx import Document

def extract_text_from_pdf(file):
    text = ""
    with pdfplumber.open(file) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""
    return text


def extract_text_from_docx(file):
    doc = Document(file)
    text = "\n".join(paragraph.text for paragraph in doc.paragraphs)
    return text


def parse_resume_text(text: str):
    # Extract email
    email = re.findall(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}", text)
    
    # Extract phone
    phone = re.findall(r"\+?\d[\d -]{8,13}\d", text)

    # Very basic name extraction (first line)
    first_line = text.strip().split("\n")[0]

    # Skill extraction
    SKILL_SET = ["Python", "FastAPI", "Flask", "Django", "SQL", "AWS", "Docker", "JavaScript"]
    found_skills = [skill for skill in SKILL_SET if skill.lower() in text.lower()]

    return {
        "name": first_line,
        "email": email[0] if email else None,
        "phone": phone[0] if phone else None,
        "skills": found_skills,
        "raw_text": text
    }


def parse_resume(file_path: str, file_ext: str):
    if file_ext == ".pdf":
        text = extract_text_from_pdf(file_path)
    elif file_ext == ".docx":
        text = extract_text_from_docx(file_path)
    else:
        raise ValueError("Unsupported file type")

    return parse_resume_text(text)
