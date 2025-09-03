import pdfplumber

def pdf_to_text(pdf_path, txt_path):
    text = ""
    with pdfplumber.open(pdf_path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:  # Prevent errors if extract_text() returns None
                text += page_text + "\n"
    
    # Write once after extracting all pages
    with open(txt_path, "w", encoding="utf-8") as f:
        f.write(text)


# Use raw string or forward slashes for file paths
pdf_to_text(r"HistoryDB/Chandragupta_Maurya.pdf", r"HistoryDB/Chandragupta_Maurya.txt")
