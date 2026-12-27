
import re
import json
from pathlib import Path

from backend.document_loader import load_pdfs

PROJECT_ROOT = Path(__file__).resolve().parent.parent
OUTPUT_FILE = PROJECT_ROOT / "data" / "processed_pages.jsonl"


def clean_text(text):
    # Normalize Windows and Unix line endings
    text = text.replace("\r\n", "\n").replace("\r", "\n")

    # Remove unwanted control characters, preserving newlines and tabs
    text = re.sub(r"[^\S\n]+", " ", text)

    # Remove extra spaces at the beginning and end of lines
    lines = [line.strip() for line in text.split("\n")]

    # Remove repeated empty lines
    cleaned_lines = []
    for line in lines:
        if line or (cleaned_lines and cleaned_lines[-1]):
            cleaned_lines.append(line)

    return "\n".join(cleaned_lines).strip()


def preprocess_pages(pages):
    processed = []

    for page in pages:
        cleaned = clean_text(page["text"])

        if cleaned:
            processed.append({
                "source": page["source"],
                "page": page["page"],
                "text": cleaned
            })

    return processed


def save_pages(pages):
    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        for page in pages:
            file.write(json.dumps(page, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    print("Loading PDF documents...")

    pages = load_pdfs()
    processed_pages = preprocess_pages(pages)

    save_pages(processed_pages)

    print("Text preprocessing completed!")
    print("Original pages:", len(pages))
    print("Cleaned pages:", len(processed_pages))
    print("Saved to:", OUTPUT_FILE)
