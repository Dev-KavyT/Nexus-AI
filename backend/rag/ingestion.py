
from pypdf import PdfReader
from pathlib import Path
from io import BytesIO


# Extract text from PDF

def extract_pdf_text(file_bytes: bytes):

    pdf_file = BytesIO(file_bytes)

    reader = PdfReader(pdf_file)

    extracted_text = ""

    for page_number, page in enumerate(reader.pages):

        page_text = page.extract_text()

        if page_text:
            extracted_text += page_text + "\n"

    return extracted_text


# Clean extracted text

def clean_text(text: str):

    text = text.replace("\x00", "")

    lines = text.splitlines()

    cleaned_lines = []

    for line in lines:

        line = line.strip()

        if line:
            cleaned_lines.append(line)

    return "\n".join(cleaned_lines)
