# 🎓 SMU FAQ RAG Chatbot

A local Retrieval-Augmented Generation (RAG) chatbot that answers questions strictly from a cleaned Saint Mary's University FAQ dataset (`data/faq_data_cleaned.csv`) using Sentence Transformers, ChromaDB, Ollama, and Streamlit.

## ✨ Key Features
- **Local Semantic Search:** Encodes 250 cleaned FAQ entries with `all-MiniLM-L6-v2` (384-dimensional normalized embeddings) and indexes them in a persistent ChromaDB cosine collection (`chroma_db/`).
- **Grounded Answer Generation:** Uses local Ollama (`llama3.2`) at `temperature=0.0` with strict context-only prompting so answers stay faithful to retrieved FAQ records.
- **Hallucination Guardrails:** Filters weak matches using a configurable similarity threshold (`0.35` default) and returns `"I could not find this information in the provided dataset."` when no relevant context exists.
- **Interactive Streamlit UI:** Includes session chat history, inline `row_id` citations, expandable source cards, custom CSV/JSON dataset upload, and a live session evaluation dashboard.

## 🗂️ Project Structure
```text
rag-dataset-chatbot/
├── app.py                     # Streamlit web interface
├── data/
│   └── faq_data_cleaned.csv   # Cleaned 250-row SMU FAQ dataset
├── chroma_db/                 # Persistent ChromaDB vector store
├── src/
│   ├── __init__.py            # Package exports
│   ├── data_loader.py         # CSV loading and validation
│   ├── preprocessing.py       # Document formatting and metadata extraction
│   ├── embeddings.py          # Sentence Transformers embedding helpers
│   ├── vector_store.py        # ChromaDB collection setup and batch upserts
│   ├── retriever.py           # Top-k cosine search and threshold filtering
│   ├── llm.py                 # Ollama grounded prompting and fallback logic
│   └── chatbot.py             # End-to-end RAG initialization and query pipeline
├── test_report.md             # 12-case evaluation report (factual, paraphrased, out-of-dataset)
├── requirements.txt           # Python dependencies
├── .gitignore                 # Ignored environments, caches, and scratch files
└── README.md                  # Project documentation
```

## ⚙️ Setup & Installation

1. **Create and activate a virtual environment:**
   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

2. **Install Python dependencies:**
   ```powershell
   pip install -r requirements.txt
   ```

3. **Pull the local Ollama model and start Ollama:**
   ```powershell
   ollama pull llama3.2
   ```

## 🚀 Run the Application

From the project root directory:
```powershell
streamlit run app.py
```
Open `http://localhost:8501` in your browser to interact with the chatbot.

## 🧪 Testing & Evaluation
- Full test cases covering **factual**, **paraphrased**, **out-of-dataset**, **retrieval**, and **grounding** checks are documented in [`test_report.md`](test_report.md).

