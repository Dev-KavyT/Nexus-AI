# NEXUS AI 🧠
### Multi-Agent Enterprise Intelligence System

NEXUS AI is an AI-powered enterprise intelligence platform that combines **Retrieval-Augmented Generation (RAG), multi-agent orchestration, and web research** to answer questions using both internal documents and external information.

Users can upload PDF documents, ask questions about their content, retrieve relevant information through semantic search, and perform web-based research through specialized AI agents.

---

## ✨ Features

- **Document Intelligence:** Upload PDF documents and extract their text for processing.
- **Semantic Search:** Generate vector embeddings and retrieve relevant document chunks using pgvector.
- **RAG-Based Question Answering:** Generate context-aware answers grounded in uploaded documents.
- **Multi-Agent Architecture:** Route user queries to specialized agents based on the task.
- **Web Research:** Retrieve recent information using Tavily search.
- **AI-Powered Analysis:** Analyze information gathered from documents and web research.
- **Conversation Management:** Store conversations and messages in Supabase.
- **Agent Analytics:** Track agent execution, token usage, latency, and execution status.
- **Interactive Dashboard:** Access chat, document uploads, and analytics through a web interface.

---

## 🏗️ System Architecture

NEXUS AI uses a manager-based architecture in which a Manager Agent determines which specialized agents should handle a user's query.

```text
                    USER
                      |
                      v
                FRONTEND UI
                      |
                      v
                 FASTAPI API
                      |
                      v
                 MANAGER AGENT
                      |
          +-----------+-----------+
          |           |           |
          v           v           v
       RAG AGENT  RESEARCH AGENT  ANALYSIS AGENT
          |           |           |
          v           v           v
      SUPABASE      TAVILY       LLM
      PGVECTOR      SEARCH
          |           |
          +-----+-----+
                |
                v
          FINAL RESPONSE
                |
                v
             FRONTEND
```

### Document Processing Pipeline

```text
       PDF UPLOAD
            |
            v
      TEXT EXTRACTION
            |
            v
        TEXT CLEANING
            |
            v
      TEXT CHUNKING
            |
            v
    GEMINI EMBEDDINGS
            |
            v
   SUPABASE + PGVECTOR
            |
            v
    SEMANTIC RETRIEVAL
            |
            v
       RAG AGENT
            |
            v
      GROQ LLM RESPONSE
```

---

## 🛠️ Tech Stack

| Component | Technology |
|---|---|
| Backend | Python, FastAPI |
| Frontend | HTML, CSS, JavaScript |
| LLM Provider | Groq |
| Embedding Model | Google Gemini Embeddings |
| Vector Database | Supabase PostgreSQL + pgvector |
| Database | Supabase |
| Web Search | Tavily |
| Agent Orchestration | LangGraph |
| Document Processing | PyPDF |
| Text Chunking | LangChain Text Splitters |
| Environment Management | python-dotenv |

---

## 📂 Project Structure

```text
NEXUS-AI/
│
├── backend/
│   ├── agents/
│   │   ├── manager.py
│   │   ├── rag_agent.py
│   │   ├── research_agent.py
│   │   └── analysis_agent.py
│   │
│   ├── database/
│   │   ├── supabase_client.py
│   │   └── chunk_store.py
│   │
│   ├── evaluation/
│   │   └── evaluate.py
│   │
│   ├── graph/
│   │   ├── state.py
│   │   └── workflow.py
│   │
│   ├── rag/
│   │   ├── ingestion.py
│   │   ├── chunking.py
│   │   ├── embeddings.py
│   │   └── retrieval.py
│   │
│   ├── routes/
│   │   ├── chat.py
│   │   ├── documents.py
│   │   └── analytics.py
│   │
│   ├── services/
│   │   ├── llm_service.py
│   │   ├── web_search.py
│   │   ├── token_tracker.py
│   │   └── conversation_service.py
│   │
│   ├── config.py
│   ├── main.py
│   └── requirements.txt
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
│
├── experiments/
│   ├── chunking_experiments.py
│   ├── embedding_comparison.py
│   ├── model_comparison.py
│   └── prompt_experiments.py
│
├── tests/
├── .env.example
├── .gitignore
└── README.md
```

---

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Dev-KavyT/Nexus-AI.git
cd Nexus-AI
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows PowerShell**
```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
cd backend
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the root directory.

```env
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=your_groq_model

GEMINI_API_KEY=your_gemini_api_key

SUPABASE_URL=your_supabase_project_url
SUPABASE_KEY=your_supabase_key

TAVILY_API_KEY=your_tavily_api_key
```

**Never commit your `.env` file or expose your API keys publicly.**

### 5. Run the backend

From the `backend` directory:

```bash
uvicorn main:app --reload
```

Backend runs at:

`http://127.0.0.1:8000`

Interactive API documentation:

`http://127.0.0.1:8000/docs`

### 6. Run the frontend

Open `frontend/index.html` using a local development server, such as the VS Code Live Server extension.

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/documents/upload` | Upload and process a PDF |
| POST | `/chat/` | Submit a query to the multi-agent system |
| GET | `/analytics/` | Retrieve agent and usage analytics |
| GET | `/` | Backend root endpoint |
| GET | `/health` | Check backend health |

---

## 🧪 Experiments

The `experiments/` directory contains experiments related to:

- Different text chunking strategies.
- Embedding model comparisons.
- LLM model comparisons.
- Prompt engineering experiments.

These experiments help investigate the impact of different configurations on retrieval and response quality.

---

## 🚧 Future Improvements

- Add a conversational agent for general-purpose queries.
- Improve agent routing and support parallel agent execution.
- Implement comprehensive RAG evaluation using RAGAS.
- Add hallucination detection and answer faithfulness scoring.
- Improve retrieval using metadata filtering and reranking.
- Add support for more document formats.
- Improve conversation context and memory management.
- Add authentication and user-specific document access.
- Enhance dashboard visualizations and monitoring.

---

## 🎯 Project Objective

The goal of NEXUS AI is to explore how multiple specialized AI agents can work together to build a more capable enterprise intelligence system.

### Screenshots
<img width="952" height="439" alt="image" src="https://github.com/user-attachments/assets/a07cce51-7317-43a0-8ac5-7c8a2d027627" />
<img width="952" height="422" alt="image" src="https://github.com/user-attachments/assets/db5742b1-8240-44ff-a616-a0faf51de68c" />
<img width="952" height="472" alt="image" src="https://github.com/user-attachments/assets/bd579a9c-826b-4717-a5b5-9e03d3d7453c" />




By combining internal knowledge retrieval, external research, and AI-powered analysis, the platform aims to provide more contextual and useful answers than a standalone chatbot.

---

**Built with Python, FastAPI, LangGraph, Groq, Gemini, and Supabase.**
