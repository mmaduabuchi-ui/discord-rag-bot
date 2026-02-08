from transformers import pipeline

# Initialize QA pipeline
qa_pipeline = pipeline("question-answering", model="distilbert-base-uncased-distilled-squad")

def generate_answer(query, relevant_docs):
    context = " ".join([doc["content"] for doc in relevant_docs])
    if not context:
        return "Sorry, I could not find relevant information."
    
    result = qa_pipeline(question=query, context=context)
    return result["answer"]