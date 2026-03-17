from fastapi import FastAPI
from pydantic import BaseModel
import requests
import os

app = FastAPI()

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

class Question(BaseModel):
    question: str

@app.post("/ask")
def ask_ai(q: Question):
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key={GOOGLE_API_KEY}"

    headers = {"Content-Type": "application/json"}
    
    data = {
        "contents": [{
            "parts": [{"text": q.question}]
        }]
    }

    response = requests.post(url, headers=headers, json=data)
    result = response.json()

    try:
        answer = result["candidates"][0]["content"]["parts"][0]["text"]
    except:
        answer = "Error generating answer."

    return {"answer": answer}