# DocuMind AI
<img width="1365" height="622" alt="Screenshot 2026-05-18 110935" src="https://github.com/user-attachments/assets/a6e5b6a4-ffba-420d-8199-1acb887bb1d6" />




<img width="1351" height="605" alt="Screenshot 2026-05-18 112713" src="https://github.com/user-attachments/assets/bd7c4635-8f9e-4167-9a25-ba00c98827db" />


DocuMind AI is an AI-powered document assistant that lets users upload documents and ask questions about their contents. It extracts text from uploaded files, converts the text into searchable chunks, stores embeddings in ChromaDB, retrieves the most relevant chunks for each question, and uses a Groq-hosted LLM to generate answers.

## Features

- Upload and process PDF, DOCX, XLSX, and CSV files
- Extract readable text from documents
- Split document text into overlapping chunks for better retrieval
- Generate semantic embeddings using `all-MiniLM-L6-v2`
- Store and search document chunks with ChromaDB
- Ask natural-language questions in a Streamlit chat interface
- Generate context-aware answers using Groq's `llama-3.3-70b-versatile` model
- Keep local uploads, vector database files, and secrets out of Git

## Architecture

```mermaid
flowchart LR
    User["User"] --> UI["Streamlit UI<br/>app.py"]
    UI --> Upload["Upload document<br/>PDF, DOCX, XLSX, CSV"]
    Upload --> Extract["Extract text<br/>pdf_processor.py"]
    Extract --> Chunk["Create overlapping chunks"]
    Chunk --> Embed["Generate embeddings<br/>embeddings.py"]
    Embed --> Store["Store vectors + chunks<br/>ChromaDB / db"]

    User --> Question["Ask a question"]
    Question --> QueryEmbed["Embed question"]
    QueryEmbed --> Search["Semantic search<br/>vector_store.py"]
    Search --> Context["Top relevant chunks"]
    Context --> LLM["Groq LLM<br/>llm.py"]
    LLM --> Answer["Answer in chat"]
    Answer --> User
```

## How It Works

1. The user uploads a document from the Streamlit sidebar.
2. The uploaded file is saved locally inside the `uploads/` directory.
3. `pdf_processor.py` detects the file type and extracts text from the document.
4. The extracted text is split into chunks of about 500 words with overlap.
5. `embeddings.py` loads the SentenceTransformer model and converts each chunk into an embedding.
6. `vector_store.py` saves the chunks and embeddings in a persistent ChromaDB collection.
7. When the user asks a question, the question is also converted into an embedding.
8. ChromaDB searches for the most semantically relevant document chunks.
9. `llm.py` sends the question and retrieved context to Groq.
10. The LLM returns an answer, which is displayed in the chat interface.

## Project Structure

```text
.
├── app.py              # Streamlit app and chat UI
├── pdf_processor.py    # Text extraction and chunking logic
├── embeddings.py       # SentenceTransformer embedding model
├── vector_store.py     # ChromaDB save and search functions
├── llm.py              # Groq LLM response generation
├── requirements.txt    # Python dependencies
├── .gitignore          # Ignored local files and secrets
├── db/                 # Local ChromaDB database, ignored by Git
└── uploads/            # Uploaded files, ignored by Git
```

## Setup

### 1. Clone the repository

```bash
git clone https://github.com/suchit-10/DocuMind.git
cd DocuMind
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

```bash
# Windows
.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Add environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key_here
```

## Run the App

```bash
streamlit run app.py
```

Open the local Streamlit URL in your browser, upload a document, and start asking questions.

## Supported File Types

| File type | Parser |
| --- | --- |
| PDF | `pdfplumber` |
| DOCX | `python-docx` |
| XLSX | `openpyxl` |
| CSV | Python `csv` module |

## Notes

- `.env` is ignored so API keys are not committed.
- `uploads/` is ignored because uploaded documents may contain private data.
- `db/` is ignored because ChromaDB data is generated locally.
- The current vector collection is recreated when a new document is processed.

## Tech Stack

- Python
- Streamlit
- SentenceTransformers
- ChromaDB
- Groq API
- pdfplumber
- python-docx
- openpyxl
