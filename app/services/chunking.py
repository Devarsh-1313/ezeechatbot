def chunk_text(text, chunk_size=400, overlap=50):
    if not text or not text.strip():
        return []

    words = text.split()

    # ✅ Handle very small text
    if len(words) <= chunk_size:
        return [text.strip()]

    chunks = []

    for i in range(0, len(words), chunk_size - overlap):
        chunk = " ".join(words[i:i + chunk_size]).strip()
        if chunk:
            chunks.append(chunk)

    return chunks
