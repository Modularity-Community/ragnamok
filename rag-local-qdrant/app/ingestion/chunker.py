# sementara, after mvp ganti ke method token-based chunking

def chunk_text(
    text: str,
    chunk_size: int = 800,
    chunk_overlap: int = 150
) -> list[str]:
    """
    potong text menjadi bbrp bagian (chunk).
    chunk_size & chunk_overlap berbasis karakter, bukan token.
    """
    
    if not text:
        return []
    
    chunks = []
    start = 0
    text_length = len(text)
    
    while start < text_length:
        end = start + chunk_size
        chunk = text[start:end].strip()
        
        if chunk:
            chunks.append(chunk)
            
        start += chunk_size - chunk_overlap
        
    return chunks
    