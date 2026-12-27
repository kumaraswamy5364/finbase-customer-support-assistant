
# FinBase Customer Support Assistant

An AI-powered FinTech customer support assistant built using Retrieval-Augmented Generation (RAG), Google Gemini, Sentence Transformers, and ChromaDB.

The application answers customer questions about banking, UPI payments, credit cards, personal loans, fixed deposits, savings accounts, and KYC using information from the provided PDF knowledge base. It also displays source documents and page references.

## Features

- PDF document ingestion and text extraction
- Text preprocessing and chunking
- Semantic search using Sentence Transformers
- Vector storage using ChromaDB
- AI-powered answers using Google Gemini
- Source document and page references
- Interactive chatbot using Streamlit
- RAG evaluation using predefined test questions

## Technology Stack

- Python
- Streamlit
- Google Gemini API
- Sentence Transformers
- ChromaDB
- PyMuPDF
- FastAPI
- Python-dotenv

## Initial setup

1. Clone the repository:

   ```bash
   git clone https://github.com/kumaraswamy5364/finbase-customer-support-assistant.git
   ```

2. Navigate to the project directory:

   ```bash
   cd finbase-customer-support-assistant
   ```

3. Create and activate a Python virtual environment:

   ```bash
   python -m venv venv
   ```

   Windows:

   ```bash
   venv\Scripts\activate
   ```

4. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

5. Create a `.env` file in the project root and add your Gemini API key:

   ```env
   GEMINI_API_KEY=your_gemini_api_key
   ```

6. Place the six knowledge-base PDF files inside the `data` folder.

## Knowledge Base Processing

Run the following commands from the project root in order:

1. Extract PDF text:

   ```bash
   python -m backend.document_loader
   ```

2. Preprocess extracted text:

   ```bash
   python -m backend.preprocessing
   ```

3. Split text into chunks:

   ```bash
   python -m backend.chunking
   ```

4. Generate embeddings:

   ```bash
   python -m backend.embeddings
   ```

5. Store embeddings in ChromaDB:

   ```bash
   python -m backend.vector_store
   ```

## Run the Application

Start the Streamlit chatbot:

```bash
streamlit run app.py
```

Open the application in your browser:

http://localhost:8501

## Run RAG Evaluation

To test the assistant's answers and retrieved sources:

```bash
python -m backend.evaluation
```

## API Documentation

The FastAPI backend is available at:

http://127.0.0.1:8000

Interactive API documentation:

http://127.0.0.1:8000/docs

## Security

- Store API keys in the `.env` file.
- Never upload `.env` or API credentials to GitHub.
- Use `.env.example` as the environment variable template.

## GitHub Repository

https://github.com/kumaraswamy5364/finbase-customer-support-assistant

## Author

FinBase – AI-Powered FinTech Customer Support Assistant
