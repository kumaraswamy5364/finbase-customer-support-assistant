
import json
from pathlib import Path
import chromadb

PROJECT_ROOT = Path(__file__).resolve().parent.parent

INPUT_FILE = PROJECT_ROOT / "data" / "embedded_chunks.jsonl"
DB_DIR = PROJECT_ROOT / "chroma_db"

COLLECTION_NAME = "finbase_knowledge"


def store_embeddings():
    if not INPUT_FILE.exists():
        raise FileNotFoundError(
            "embedded_chunks.jsonl not found. Run Task 5 first."
        )

    print("Connecting to ChromaDB...")

    client = chromadb.PersistentClient(
        path=str(DB_DIR)
    )

    # Rebuild the collection when ingestion is run again
    try:
        client.delete_collection(COLLECTION_NAME)
    except Exception:
        pass

    collection = client.create_collection(
        name=COLLECTION_NAME,
        metadata={"hnsw:space": "cosine"}
    )

    ids = []
    documents = []
    embeddings = []
    metadatas = []

    with open(INPUT_FILE, "r", encoding="utf-8") as file:
        for line in file:
            item = json.loads(line)

            ids.append(item["chunk_id"])
            documents.append(item["text"])
            embeddings.append(item["embedding"])

            metadatas.append({
                "source": item["source"],
                "page": item["page"]
            })

    if not ids:
        raise ValueError("No embedded chunks found.")

    collection.add(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas
    )

    print("Embeddings stored successfully!")
    print("Total records:", collection.count())
    print("Database location:", DB_DIR)


if __name__ == "__main__":
    store_embeddings()
