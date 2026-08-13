import pdfplumber
from docx import Document
import re


def extract_text_from_pdf(file_bytes) -> str:
    """Extracts raw text from a PDF file."""
    text = ""
    with pdfplumber.open(file_bytes) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"
    return text


def extract_text_from_docx(file_bytes) -> str:
    """Extracts raw text from a DOCX file."""
    doc = Document(file_bytes)
    text = "\n".join(para.text for para in doc.paragraphs)
    return text


def clean_text(text: str) -> str:
    """Basic cleanup: normalize whitespace."""
    text = re.sub(r'\s+', ' ', text)
    text = text.strip()
    return text


def extract_text(filename: str, file_bytes) -> str:
    """Routes to the correct extractor based on file extension."""
    if filename.lower().endswith(".pdf"):
        raw = extract_text_from_pdf(file_bytes)
    elif filename.lower().endswith(".docx"):
        raw = extract_text_from_docx(file_bytes)
    elif filename.lower().endswith(".txt"):
        raw = file_bytes.read().decode("utf-8")
    else:
        raise ValueError("Unsupported file type. Use PDF, DOCX, or TXT.")

    return clean_text(raw)