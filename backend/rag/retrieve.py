from sentence_transformers import SentenceTransformer
import numpy as np
import faiss

model = SentenceTransformer("all-MiniLM-L6-v2")

def retrieve_documents(query, documents, top_k=3):
    # Embed all documents
    doc_texts = [doc["content"] for doc in documents]
    embeddings = model.encode(doc_texts, convert_to_numpy=True)

    # Embed query
    query_embedding = model.encode([query], convert_to_numpy=True)

    # Use FAISS for similarity
    dimension = embeddings.shape[1]
    index = faiss.IndexFlatL2(dimension)
    index.add(embeddings)

    D, I = index.search(query_embedding, top_k)
    top_docs = [documents[i] for i in I[0]]
    return top_docs