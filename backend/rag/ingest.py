import os

DATA_DIR = os.path.join(os.path.dirname(__file__), "../data")

def load_documents():
    docs = []
    for filename in os.listdir(DATA_DIR):
        if filename.endswith(".txt"):
            path = os.path.join(DATA_DIR, filename)
            with open(path, "r", encoding="utf-8") as f:
                docs.append({"filename": filename, "content": f.read()})
    return docs