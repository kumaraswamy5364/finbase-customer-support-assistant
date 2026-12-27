
import json
from pathlib import Path
from sentence_transformers import SentenceTransformer

PROJECT_ROOT = Path(__file__).resolve().parent.parent
INPUT_FILE = PROJECT_ROOT / "data" / "chunks.jsonl"
OUTPUT_FILE = PROJECT_ROOT / "data" / "embedded_chunks.jsonl"

MODEL_NAME = "all-MiniLM-L6-v2"


def generate_embeddings():
    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            "chunks.jsonl not found. Run the chunking step first."
        )

    print("Loading embedding model...")
    model = SentenceTransformer(MODEL_NAME)

    chunks = []

    with open(INPUT_FILE, "r", encoding="utf-8") as file:
        for line in file:
            chunks.append(json.loads(line))

    if not chunks:
        raise ValueError("No text chunks found.")

    print("Generating embeddings...")
    texts = [chunk["text"] for chunk in chunks]

    vectors = model.encode(
        texts,
        normalize_embeddings=True,
        show_progress_bar=True
    )

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        for chunk, vector in zip(chunks, vectors):
            result = {
                **chunk,
                "embedding": vector.tolist()
            }
            file.write(json.dumps(result, ensure_ascii=False) + "\n")

    print("Embedding generation completed!")
    print("Total embeddings:", len(chunks))
    print("Vector dimensions:", len(vectors[0]))
    print("Saved to:", OUTPUT_FILE)


if __name__ == "__main__":
    generate_embeddings()
