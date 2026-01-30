import pdfplumber

def extract_text(pdf_path: str) -> str:
    full_text=[]

    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            text=page.extract_text()
            if text:
                full_text.append(text)
    final_text="\n".join(full_text)
    return final_text
