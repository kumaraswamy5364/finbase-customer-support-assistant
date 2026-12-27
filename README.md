# FinBase Customer Support Assistant

An AI-powered FinTech customer support assistant built with Retrieval-Augmented Generation (RAG).

## Initial setup

1. Create and activate a Python virtual environment.
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Start the backend from the project root:

   ```bash
   uvicorn backend.main:app --reload
   ```

4. Open http://127.0.0.1:8000 in your browser.
5. API documentation: http://127.0.0.1:8000/docs

The RAG pipeline and PDF ingestion will be added in the next project steps.
