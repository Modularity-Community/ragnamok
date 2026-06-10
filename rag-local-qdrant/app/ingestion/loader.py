from pathlib import Path

SUPPORTED_EXTENSIONS = {".txt", ".md"}

def load_document(file_path: str) -> dict:
    path = Path(file_path)
    
    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")
    
    if path.suffix.lower() not in SUPPORTED_EXTENSIONS:
        raise FileNotFoundError(f"Unsupported file type: {path.suffix}")
    
    text = path.read_text(encoding="utf-8", errors="ignore")
    
    return {
        "filename": path.name,
        "file_path": str(path),
        "file_type": path.suffix.lower().replace(".", ""),
        "text": text,
    }
    
def load_documents_from_folder(folder_path: str) -> list[dict]:
    folder = Path(folder_path)
    
    if not folder.exists():
        raise FileNotFoundError(f"Folder not found: {folder_path}")
    
    documents = []
    
    for file_path in folder.rglob("*"):
        if file_path.is_file() and file_path.suffix.lower() in SUPPORTED_EXTENSIONS:
            documents.append(load_document(str(file_path)))
            
    return documents