import fitz  # PyMuPDF

def extract_and_chunk_pdf(file_path, max_chunk_length=500):
    doc = fitz.open(file_path)
    full_text = ""
    for page in doc:
        full_text += page.get_text()
    doc.close()

    chunks = []
    while len(full_text) > max_chunk_length:
        split_at = full_text[:max_chunk_length].rfind(".")
        split_at = split_at if split_at != -1 else max_chunk_length
        chunks.append(full_text[:split_at + 1].strip())
        full_text = full_text[split_at + 1:].strip()
    if full_text:
        chunks.append(full_text.strip())
    return chunks
