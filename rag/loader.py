"""
loader.py

Loads PDF, DOCX and TXT files.
Returns extracted text and useful metadata.
"""

import os

from pypdf import PdfReader

# DOCX import is done lazily inside load_docx to avoid import-time errors
Document = None


def load_pdf(file_path):
    """
    Load text from a PDF file.
    Returns:
        text, page_count
    """

    reader = PdfReader(file_path)

    text = ""

    for page in reader.pages:

        extracted_text = page.extract_text()

        if extracted_text:
            text += extracted_text + "\n"

    return text, len(reader.pages)


def load_docx(file_path):
    """
    Load text from a DOCX file.
    Returns:
        text, page_count (N/A)
    """

    try:
        from docx import Document as _Document
    except ImportError:
        raise ImportError(
            "python-docx is required to load .docx files. Install with 'pip install python-docx'."
        )

    document = _Document(file_path)

    text = ""

    for para in document.paragraphs:
        text += para.text + "\n"

    return text, "N/A"


def load_txt(file_path):
    """
    Load text from a TXT file.
    Returns:
        text, page_count (N/A)
    """

    with open(file_path, "r", encoding="utf-8") as file:
        text = file.read()

    return text, "N/A"


def load_document(file_path):
    """
    Automatically detects file type and loads it.

    Supported:
        PDF
        DOCX
        TXT
    """

    extension = os.path.splitext(file_path)[1].lower()

    if extension == ".pdf":
        return load_pdf(file_path)

    elif extension == ".docx":
        return load_docx(file_path)

    elif extension == ".txt":
        return load_txt(file_path)

    else:
        raise ValueError(
            "Unsupported file type. Please upload PDF, DOCX or TXT."
        )