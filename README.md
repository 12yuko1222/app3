# 🚀 Clinical Trial Guidelines RAG Assistant (LangChain & Groq)

A professional, enterprise-grade **Retrieval-Augmented Generation (RAG)** pipeline designed to analyze and audit medical protocols and clinical trial guidelines. Built on top of **LangChain**, **ChromaDB**, and **Groq (Llama 3.1)**, this intelligent assistant mitigates hallucinations and guarantees strictly evidence-based reasoning with transparent data verification.

---

## ✨ Key Features
- **Zero-Hallucination Guardrails:** Strict system prompts restrict the LLM to reply *only* based on the retrieved context from clinical reference materials.
- **Advanced Orchestration:** Leveraging **LCEL (LangChain Expression Language)** for an optimized, transparent, and seamless RAG pipeline.
- **Blazing Fast Responses:** Powered by **Groq Cloud API** running ultra-low latency open-weights models.
- **Local Semantic Storage:** Powered by a highly efficient production-ready local **ChromaDB** vector database.

---

## 🛠️ Architecture & Tech Stack

- **Framework:** LangChain (Core, Groq, Community)
- **Large Language Model (LLM):** `llama-3.1-8b-instant` via Groq
- **Vector Database:** ChromaDB (Local Persistent Client)
- **Environment Management:** Python `python-dotenv`

---

## 📂 Project Structure

```text
├── chroma_db/             # Local Persistent Vector Database (Ignored by Git)
├── data/                  # Source Clinical Guidelines & PDF Materials
├── .env                   # Local Environment Variables (API Keys - Private)
├── .gitignore             # Specifies intentionally untracked files to ignore
├── fill_db.py             # Script to chunk, embed, and feed PDFs into ChromaDB
├── ask.py                 # The main LangChain-driven RAG Query Script
└── requirements.txt       # Project python dependencies