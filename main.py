from fastapi import FastAPI
from pydantic import BaseModel
import requests
import os

app = FastAPI(title="Gemini Console API")

class Query(BaseModel):
    question: str

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Use the available model
MODEL_NAME = "gemini-2.5-flash"  # ✅ replace with any from list_models.py output

@app.get("/")
def home():
    return {"message": "Gemini API is running. Use /ask endpoint."}

@app.post("/ask")
def ask(query: Query):
    if not GEMINI_API_KEY:
        return {"error": "Gemini API key not found"}

    url = (
        f"https://generativelanguage.googleapis.com/v1/models/"
        f"{MODEL_NAME}:generateContent?key={GEMINI_API_KEY}"
    )

    payload = {
        "contents": [
            {
                "parts": [{"text": query.question}]
            }
        ]
    }

    response = requests.post(url, json=payload)

    if response.status_code != 200:
        return {
            "error": "Gemini API error",
            "status": response.status_code,
            "details": response.text
        }

    data = response.json()

    try:
        answer = data["candidates"][0]["content"]["parts"][0]["text"]
    except Exception:
        return {"error": "Invalid Gemini response", "raw": data}

    return {"answer": answer}
