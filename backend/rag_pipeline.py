
import os
from pathlib import Path

import chromadb
from dotenv import load_dotenv
from google import genai
from sentence_transformers import SentenceTransformer

PROJECT_ROOT = Path(__file__).resolve().parent.parent

# Load API key from the root .env file
load_dotenv(PROJECT_ROOT / ".env")

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    raise ValueError(
        "GEMINI_API_KEY not found. Check your .env file."
    )

# Gemini client
client = genai.Client(api_key=API_KEY)

# Embedding model
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

# Connect to ChromaDB
chroma_client = chromadb.PersistentClient(
    path=str(PROJECT_ROOT / "chroma_db")
)

collection = chroma_client.get_collection(
    name="finbase_knowledge"
)


def retrieve_context(question, top_k=4):
    """Retrieve relevant knowledge-base chunks."""

    query_vector = embedding_model.encode(
        question,
        normalize_embeddings=True
    ).tolist()

    results = collection.query(
        query_embeddings=[query_vector],
        n_results=top_k
    )

    context_parts = []
    sources = []

    for document, metadata in zip(
        results["documents"][0],
        results["metadatas"][0]
    ):
        context_parts.append(document)

        source = {
            "file": metadata["source"],
            "page": metadata["page"]
        }

        if source not in sources:
            sources.append(source)

    return "\n\n".join(context_parts), sources


def ask_question(question):
    """Generate a grounded answer using Gemini and retrieved context."""

    context, sources = retrieve_context(question)

    if not context:
        return {
            "answer": "I couldn't find relevant information in the knowledge base.",
            "sources": []
        }

    prompt = f"""
You are FinBase, a helpful FinTech customer support assistant.

Answer the customer's question using ONLY the knowledge-base
information provided below.

Rules:
- Do not invent financial policies, fees, timelines, or guarantees.
- If the answer is not available in the context, say so clearly.
- Give a simple and helpful answer.
- Do not provide unsupported financial advice.

KNOWLEDGE BASE:
{context}

CUSTOMER QUESTION:
{question}

ANSWER:
"""

    response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt
)

    return {
        "answer": response.text or "I couldn't generate an answer.",
        "sources": sources
    }


if __name__ == "__main__":
    question = input("Ask FinBase a question: ")

    result = ask_question(question)

    print("\nFinBase Answer:")
    print(result["answer"])

    print("\nSources:")
    for source in result["sources"]:
        print(f'- {source["file"]}, Page {source["page"]}')
