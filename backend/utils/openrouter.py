import os
import requests
from dotenv import load_dotenv

load_dotenv() 

OPENROUTER_API_KEY = os.getenv("OPENROUTER_KEY")
OPENROUTER_URL = "https://openrouter.ai/api/v1/chat/completions"

HEADERS = {
    "Authorization": f"Bearer {OPENROUTER_API_KEY}",
    "Content-Type": "application/json"
}


def call_openrouter(messages, model="deepseek/deepseek-chat-v3.1:free", temperature=0.7):
    """
    Sends a list of messages to the OpenRouter API and returns the model response.
    
    Args:
        messages (list): [{"role": "system"|"user"|"assistant", "content": str}]
        model (str): The model name (default is DeepSeek Chat v3.1 free tier)
        temperature (float): Sampling temperature.
    
    Returns:
        str: The text of the model’s reply.
    """
    payload = {
        "model": model,
        "messages": messages,
        "temperature": temperature,
    }

    try:
        response = requests.post(OPENROUTER_URL, headers=HEADERS, json=payload)
        response.raise_for_status()
        data = response.json()
        return data["choices"][0]["message"]["content"]
    except Exception as e:
        print("Error communicating with OpenRouter:", e)
        return "Sorry, I’m having trouble connecting to the model right now."