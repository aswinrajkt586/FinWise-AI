from fastapi import FastAPI

from database.connection import Base, engine
from database import models

app = FastAPI(title="FinWise AI")

# Create database tables
Base.metadata.create_all(bind=engine)


@app.get("/")
def home():
    return {"message": "FinWise AI backend is running"}