"""Read text from PDF, DOCX, or TXT resumes."""
from pathlib import Path
from pypdf import PdfReader
from docx import Document

def extract_text(file_path):
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"Resume not found: {path}")
    suffix = path.suffix.lower()

    if suffix == ".pdf":
        reader = PdfReader(str(path))
        pages = [page.extract_text() or "" for page in reader.pages]
        text = "\n".join(pages)
    elif suffix == ".docx":
        doc = Document(str(path))
        text = "\n".join(p.text for p in doc.paragraphs)
        for table in doc.tables:
            for row in table.rows:
                text += "\n" + " ".join(cell.text for cell in row.cells)
    elif suffix == ".txt":
        text = path.read_text(encoding="utf-8", errors="ignore")
    else:
        raise ValueError("Please use a PDF, DOCX, or TXT resume.")

    if not text.strip():
        raise ValueError("No readable text was found. Scanned image-only PDFs may need OCR.")
    return text
