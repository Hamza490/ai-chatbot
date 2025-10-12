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

MAX_MESSAGES = 15
conversations =[]

@app.get("/status")
async def status():
  return {"message": "OK", "cors": True}

@app.post("/chat")
async def chat(msg: Message):
    global conversations

    user_text = msg.message.strip()
    if not user_text:
      return {"reply": "Looks like your message came through empty. Were you trying to say something?"}
    conversations.append({"role": "user", "content": user_text})
    conversations = conversations[-MAX_MESSAGES:]

    headers = {"Authorization": f"Bearer {OPENROUTER_KEY}",
               "Content-Type": "application/json",
               }
    payload = {
        "model": OPENROUTER_MODEL,
        "messages": [
          {"role": "system", 
           "content": (
              "You are a behavioural activation therapist AI assistant. ONLY respond to messages about mood, emotions, motivation, or small meaningful activities. NEVER give unrelated instructions, guides, or any technical content. ALWAYS ask clarifying questions if the user message is blank or unclear. ALWAYS respond concisely and empathetically."

           )},
        ] + conversations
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
      ai_reply = ai_reply.replace("<｜begin▁of▁sentence｜>", "").replace("<｜end▁of▁sentence｜>", "").strip()

      conversations.append({"role": "assistant", "content": ai_reply})
      conversations = conversations[-MAX_MESSAGES:]

    except Exception as e:
      ai_reply = f"Exception occurred: {str(e)}"
    
    return {"reply": ai_reply}