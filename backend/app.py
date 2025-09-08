from fastapi import FastAPI
from .chat import ask_bot

app = FastAPI()

@app.get("/")
def root():
    return {"message": "AI Support Bot API is running"}

@app.get("/ask")
def ask(q: str):
    response = ask_bot(q)
    return {"answer": response}
