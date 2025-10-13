from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from phases.classifier import classify_phase, extract_phase_name
from phases.prompts import get_prompt_for_phase
from utils.openrouter import call_openrouter

from dotenv import load_dotenv
import os

# --- Load environment variables ---
load_dotenv()

app = FastAPI()

# --- CORS setup ---
origins = ["http://localhost:5173"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Global conversation memory (temporary) ---
MAX_MESSAGES = 15
conversations = []

# --- Pydantic model ---
class Message(BaseModel):
    message: str


# --- Endpoints ---
@app.get("/status")
async def status():
    return {"message": "OK", "cors": True}


@app.post("/chat")
async def chat(msg: Message):
    global conversations

    user_text = msg.message.strip()
    if not user_text:
        return {
            "reply": "Looks like your message came through empty. Were you trying to say something?"
        }

    # Append user message
    conversations.append({"role": "user", "content": user_text})
    conversations = conversations[-MAX_MESSAGES:]

    # --- Phase classification ---
    # Use the entire conversation so far for classification
    phase_raw = classify_phase(str(conversations))
    phase = extract_phase_name(phase_raw)

    # --- Inject context prompt for this phase ---
    phase_prompt = get_prompt_for_phase(phase)

    # --- Prepare full conversation for OpenRouter ---
    system_prompt = {
        "role": "system",
        "content": (
            "You are a behavioural activation therapist AI assistant. "
            "ONLY respond to messages about mood, emotions, motivation, or meaningful activities. "
            "NEVER give unrelated instructions, guides, or technical information. "
            "Be concise, warm, and empathetic.\n\n"
            f"Current Behavioural Activation phase: {phase.upper()}.\n"
            f"Therapist guidance: {phase_prompt}"
        ),
    }

    full_conversation = [system_prompt] + conversations

    # --- Get AI response ---
    ai_reply = call_openrouter(full_conversation)

    # --- Clean up + append AI response ---
    ai_reply = (
        ai_reply.replace("<｜begin▁of▁sentence｜>", "")
        .replace("<｜end▁of▁sentence｜>", "")
        .strip()
    )

    conversations.append({"role": "assistant", "content": ai_reply})
    conversations = conversations[-MAX_MESSAGES:]

    return {"reply": ai_reply, "phase": phase}
