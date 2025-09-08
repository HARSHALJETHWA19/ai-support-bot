import openai
import os
import chromadb
from dotenv import load_dotenv
from .chat import ask_bot



load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

# Simple Chroma DB
chroma_client = chromadb.Client()
collection = chroma_client.create_collection("knowledge_base")

def ask_bot(question: str) -> str:
    # Search KB
    results = collection.query(query_texts=[question], n_results=2)
    context = " ".join([doc for doc in results["documents"][0]]) if results["documents"] else ""

    prompt = f"""
    You are a helpful AI support assistant.
    Context: {context}
    Question: {question}
    Answer in a friendly and professional way.
    """

    response = openai.ChatCompletion.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response["choices"][0]["message"]["content"]
