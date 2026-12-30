# FinWise AI — simplified learning scaffold

A small full-stack AI document assistant built with Streamlit, FastAPI, MySQL, Gemini and a planned FAISS RAG pipeline.

## Services
- Streamlit frontend: http://localhost:8501
- FastAPI backend: http://localhost:8000
- FastAPI docs: http://localhost:8000/docs
- MySQL from the host: 127.0.0.1:3307

## Start
1. Copy `.env.example` to `.env`.
2. Change the database passwords.
3. Run `docker compose up --build`.
4. Open the Streamlit URL and API docs.

## Important
This is a learning scaffold, not a production-ready application. Authentication, user-level authorization, secure upload handling, real Gemini calls, FAISS persistence, migrations and complete database CRUD still need implementation. Do not upload real financial records yet.

## Run backend tests locally
From the backend directory, install `requirements.txt`, then run:
`pytest`
