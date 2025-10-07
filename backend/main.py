from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

import os
import requests
from dotenv import load_dotenv

app = FastAPI();

load_dotenv()

OPENROUTER_KEY = os.getenv("OPENROUTER_KEY")
OPENROUTER_MODEL = "deepseek/deepseek-chat-v3.1:free"

origins = {
  "http://localhost:5173"
}

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)


class Message(BaseModel):
    message: str

@app.get("/status")
async def status():
  return {"message": "OK", "cors": True}

@app.post("/chat")
async def chat(msg: Message):
    user_text = msg.message

    headers = {"Authorization": f"Bearer {OPENROUTER_KEY}",
               "Content-Type": "application/json",
               }
    payload = {
        "model": OPENROUTER_MODEL,
        "messages": [
          {"role": "system", 
           "content": (
              "You are a behaviour activation therapist AI assistant."
              "Your goal is to help users improve their mood and engage in meaningful activities."
              "Always respond in English, never swearing, be empathetic, supportive, and give practical advice."
              "This is related to behavioural activation therapy and must never be a chat outside this therapy. Never give harmful or unsafe advice."
           )},
          {"role": "user", "content": user_text}
        ]
    }

    try:
      response = requests.post(
        "https://openrouter.ai/api/v1/chat/completions",
        headers=headers,
        json=payload,
        timeout=30
      )

      data = response.json()

      if response.status_code != 200:
        return {"reply": f"OpenRouter API returned {response.status_code}: {data}"}

      ai_reply = data["choices"][0]["message"]["content"]

    except Exception as e:
      ai_reply = f"Exception occurred: {str(e)}"

    return {"reply": ai_reply}