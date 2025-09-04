# file_utils.py
import PyPDF2
from docx import Document

def read_resume_file(upload):
    """
    Accepts a Streamlit UploadedFile (pdf/docx/txt) and returns plain text.
    """
    if not upload:
        return None

    name = upload.name.lower()

    try:
        if name.endswith(".pdf"):
            reader = PyPDF2.PdfReader(upload)
            text = "\n".join([page.extract_text() or "" for page in reader.pages])
            return text.strip()

        if name.endswith(".docx"):
            doc = Document(upload)
            text = "\n".join([p.text for p in doc.paragraphs])
            return text.strip()

        if name.endswith(".txt"):
            text = upload.read().decode("utf-8", errors="ignore")
            return text.strip()

        return None
    except Exception:
        return None
