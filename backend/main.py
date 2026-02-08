# backend/main.py
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from rag.rag_chain import run_rag
import time
import logging

# Setup logging
logging.basicConfig(level=logging.INFO)

app = FastAPI(title="RAG API")

# Request model
class QueryRequest(BaseModel):
    question: str

@app.post("/api/rag-query")
async def query_rag(payload: QueryRequest):
    question = payload.question.strip()
    if not question:
        raise HTTPException(status_code=400, detail="Question cannot be empty.")

    start_time = time.time()
    logging.info(f"Incoming question: {question}")

    try:
        answer = run_rag(question)
    except Exception as e:
        logging.error(f"Error generating answer: {e}")
        answer = "Sorry, I could not generate an answer."

    response_time = round(time.time() - start_time, 2)
    logging.info(f"Response time: {response_time}s")

    return {"answer": answer, "response_time": response_time}