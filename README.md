# Corrective-RAG

A locally deployable **Corrective Retrieval-Augmented Generation (CRAG)** application built with LangGraph, LangChain, Google Gemini, FAISS, and Streamlit. It evaluates retrieved PDF context before answering and automatically falls back to (or supplements with) live web search when local document coverage is weak or missing.

---

## Pipeline Overview

The workflow is compiled as a `LangGraph` state machine (`graph.py`):

```text
User Query
   │
   ▼
Retrieve (FAISS local PDF index)
   │
   ▼
Grade Documents (LLM relevance check per chunk)
   │
   ├── All chunks relevant ───────────────────────────────┐
   │                                                      │
   └── Partial or no relevant chunks                      │
          │                                               │
          ▼                                               │
       Transform Query (rewrite for web search)           │
          │                                               │
          ▼                                               │
       Web Search (DuckDuckGo)                            │
          │                                               │
          ▼                                               ▼
       Generate Answer (streamed response + cited sources)
```

* **Local Match:** Answers directly from the uploaded PDF chunks.
* **Partial Match:** Keeps relevant PDF chunks and supplements them with DuckDuckGo web search results.
* **No Match:** Discards irrelevant chunks, rewrites the query, and falls back to web search.

---

## Tech Stack

* **Orchestration:** LangGraph, LangChain
* **LLM & Embeddings:** Google Gemini (`gemini-3.5-flash-lite`, `models/gemini-embedding-001`) via `langchain-google-genai`
* **Vector Store & PDF Parsing:** FAISS (`faiss-cpu`), PyMuPDF
* **Web Search:** DuckDuckGo (`duckduckgo-search` / `ddgs`)
* **UI:** Streamlit

---

## Project Structure

```text
├── streamlit_app.py       # Streamlit UI, PDF upload, streaming, and error handling
├── graph.py               # LangGraph state machine definition
├── models/
│   ├── LLM.py             # Chat model configuration (Gemini)
│   └── EM.py              # Embedding model configuration (Gemini)
├── nodes/                 # LangGraph node wrappers (retrieve, grade, decision, transform, search, generate)
├── tools/                 # Standalone LangChain chains, prompts, FAISS indexer, and search tool
└── requirements.txt       # Direct project dependencies
```

---

## Getting Started

### 1. Clone the Repository
```bash
git clone https://github.com/deep790-sudo/Corrective-RAG.git
cd Corrective-RAG
```

### 2. Create a Virtual Environment & Install Dependencies
```bash
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Configure Your API Key
This project requires your own **Google Gemini API key** (you can generate one in [Google AI Studio](https://aistudio.google.com/)).

Create a `.env` file in the project root (the same directory as `streamlit_app.py`) and add your key:

```env
GEMINI_API_KEY=your_api_key_here
```

`streamlit_app.py` automatically loads this file via `python-dotenv` at startup.

> **Want to change the model or provider?**
> * Edit **`models/LLM.py`** to change the chat model name, retry count, or swap `ChatGoogleGenerativeAI` for another LangChain chat model (e.g., OpenAI, Ollama).
> * Edit **`models/EM.py`** to change the embedding model used for FAISS indexing and retrieval.

### 4. Run the Application
```bash
streamlit run streamlit_app.py
```

Upload a PDF in the browser interface, enter your question, and submit. If no PDF is uploaded, the app falls back to direct LLM streaming.
