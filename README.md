# RAG Project

A lightweight RAG system for PDF ingestion and question answering.

The app has two user-facing parts:

1. A Streamlit UI for uploading PDFs and asking questions.
2. A FastAPI + Inngest backend that chunks PDFs, creates embeddings, stores vectors in Qdrant, and generates answers with Gemini-compatible OpenAI APIs.

## Architecture

```mermaid
flowchart LR
	U[User] --> S[Streamlit UI]
	S --> B[FastAPI backend]
	B --> I[Inngest functions]
	I --> Q[Qdrant vector store]
	I --> G[Gemini API]
	B --> Q
```

## What you need to deploy

This system is easiest to deploy as three separate components:

1. Streamlit frontend
2. FastAPI backend
3. Qdrant vector database

You also need a Gemini API key for embeddings and answer generation.

## Local setup

1. Create a `.env` file from your environment values.
2. Start Qdrant locally on port `6333`.
3. Run the backend:

```bash
uv run uvicorn main:app
```

4. Run the Streamlit UI:

```bash
uv run streamlit run streamlit_app.py
```

## Required environment variables

Set these before running the app:

- `GEMINI_API_KEY`
- `GEMINI_BASE_URL` if you are not using the default Gemini OpenAI-compatible endpoint
- `GEMINI_CHAT_MODEL`
- `GEMINI_EMBED_MODEL`
- `GEMINI_EMBED_DIM`
- `QDRANT_URL`
- `QDRANT_COLLECTION`
- `QDRANT_DIM`
- `UPLOADS_DIR`
- `INNGEST_APP_ID`
- `INNGEST_IS_PRODUCTION`
- `BACKEND_URL` for the Streamlit app when the backend is not on the same host

## Recommended deployment approach

The simplest production setup is:

1. Host the FastAPI backend as a web service or container.
2. Host Streamlit as a separate web service or container.
3. Run Qdrant as a managed service or a persistent container.
4. Point `QDRANT_URL` and `BACKEND_URL` at the deployed services.

Because Qdrant holds the vector index, do not deploy it as an ephemeral container unless you are okay losing data on restart.

## Notes on the current code

- The backend currently expects Qdrant at `localhost:6333` unless you set `QDRANT_URL`.
- The Streamlit app currently expects the backend at `http://127.0.0.1:8000` unless you set `BACKEND_URL`.
- `uploads/` is used for temporary PDF storage.

## Project files

- `main.py` - FastAPI and Inngest backend
- `streamlit_app.py` - Streamlit UI
- `data_loader.py` - PDF chunking and embedding helpers
- `vector_db.py` - Qdrant wrapper
- `custom_types.py` - shared type helpers

## Common deployment checklist

1. Confirm the Gemini API key is set in the target environment.
2. Confirm the backend can reach Qdrant.
3. Confirm the Streamlit app can reach the backend.
4. Make sure the Qdrant volume is persistent.
5. Verify PDF uploads work end to end before opening the app publicly.


<img width="1590" height="827" alt="image" src="https://github.com/user-attachments/assets/d1a0a18a-22ae-4b7b-a59b-05ac2797fafe" />
<img width="896" height="822" alt="image" src="https://github.com/user-attachments/assets/f87db5ec-2d17-42ba-8d8b-3b748cf94dfd" />
<img width="1536" height="830" alt="image" src="https://github.com/user-attachments/assets/277303c3-efd5-470c-9757-a040ab7b5633" />

