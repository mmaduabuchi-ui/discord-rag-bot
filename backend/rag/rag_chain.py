# backend/rag/rag_chain.py
from rag.ingest import load_documents
from rag.retrieve import retrieve_documents
from rag.generate import generate_answer

def run_rag(query: str):
    """
    Main RAG pipeline:
    1. Load all documents from the index
    2. Retrieve the most relevant ones for the query
    3. Generate an answer based on those relevant documents
    """
    # Load all documents (from your ingest/index)
    documents = load_documents()
    if not documents:
        return "No documents found. Please ingest some data first."

    # Retrieve relevant documents for the question
    relevant_docs = retrieve_documents(query, documents)
    if not relevant_docs:
        return "No relevant information found."

    # Generate an answer based on the retrieved documents
    answer = generate_answer(query, relevant_docs)

    return answer