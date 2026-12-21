import os
from pathlib import Path
from pypdf import PdfReader

def load_document(file_path: str) -> str:
    """Extract text from PDF or txt file."""
    path = Path(file_path)
    if not path.exists():
        raise FileNotFoundError(f"File not found: {file_path}")

    if path.suffix.lower() == '.pdf':
        reader = PdfReader(str(path))
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
        return text
    elif path.suffix.lower() == '.txt':
        return path.read_text(encoding='utf-8')
    else:
        raise ValueError(f"Unsupported file type: {path.suffix}")

def load_documents(file_paths: list) -> list:
    """Load multiple documents and return list of (text, source) tuples."""
    documents = []
    for file_path in file_paths:
        try:
            text = load_document(file_path)
            documents.append((text, file_path))
        except Exception as e:
            print(f"Error loading {file_path}: {e}")
    return documents

if __name__ == "__main__":
    # Simple test
    import sys
    if len(sys.argv) > 1:
        print(load_document(sys.argv[1]))