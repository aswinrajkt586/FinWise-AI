# FastAPI application entry point.
# Routers are attached here so endpoint code stays in the routes folder.

from fastapi import FastAPI
from routes.chat import router as chat_router
from routes.documents import router as documents_router

app = FastAPI(title="FinWise AI API", version="0.1.0")

@app.get("/health")
def health():
    # Simple health endpoint used to check whether the API is running.
    return {"status": "ok"}

app.include_router(chat_router, prefix="/api")
app.include_router(documents_router, prefix="/api")
