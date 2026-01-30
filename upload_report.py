from pathlib import Path
import shutil
import logging

UPLOAD_DIR = Path("reports")
UPLOAD_DIR.mkdir(exist_ok=True)

def upload_pdf():   
    logging.getLogger("pdfminer").setLevel(logging.ERROR)
    print("Drag & drop the PDF here and press Enter:")
    pdf_path = input().strip()
    pdf_path = pdf_path.strip("'\"")
    pdf_path = Path(pdf_path)

    if not pdf_path.exists():
        raise FileNotFoundError("File not found")

    if pdf_path.suffix.lower()!= ".pdf":
        raise ValueError("Only PDF files are allowed")

    dest = UPLOAD_DIR/pdf_path.name
    shutil.copy(pdf_path, dest)

    print(f"PDF uploaded to: {dest}")
    return dest
