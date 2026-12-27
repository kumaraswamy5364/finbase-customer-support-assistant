
import json
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
INPUT_FILE = PROJECT_ROOT / "data" / "processed_pages.jsonl"
OUTPUT_FILE = PROJECT_ROOT / "data" / "chunks.jsonl"

CHUNK_SIZE = 800
CHUNK_OVERLAP = 150


def split_text(text):
    chunks = []
    start = 0

    while start < len(text):
        end = min(start + CHUNK_SIZE, len(text))

        # Try to end at a word boundary
        if end < len(text):
            space_position = text.rfind(" ", start, end)
            if space_position > start:
                end = space_position

        chunk = text[start:end].strip()

        if chunk:
            chunks.append(chunk)

        if end >= len(text):
            break

        start = max(end - CHUNK_OVERLAP, start + 1)

    return chunks


def create_chunks():
    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            "processed_pages.jsonl not found. Run preprocessing first."
        )

    all_chunks = []

    with open(INPUT_FILE, "r", encoding="utf-8") as file:
        for line in file:
            page = json.loads(line)

            text_chunks = split_text(page["text"])

            for index, chunk in enumerate(text_chunks):
                all_chunks.append({
                    "chunk_id": f'{page["source"]}_page{page["page"]}_chunk{index + 1}',
                    "source": page["source"],
                    "page": page["page"],
                    "text": chunk
                })

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        for chunk in all_chunks:
            file.write(json.dumps(chunk, ensure_ascii=False) + "\n")

    print("Chunking completed!")
    print("Total chunks:", len(all_chunks))
    print("Saved to:", OUTPUT_FILE)


if __name__ == "__main__":
    create_chunks()
