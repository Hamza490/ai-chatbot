from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI();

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
# Minimal echo response for testing CORS & JSON body parsing
  return {"reply": f"Echo: {msg.message}"}