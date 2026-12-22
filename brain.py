import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from google.genai.errors import ServerError
from tools import get_current_time, open_website, open_app

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

MODELS = ["gemini-3.5-flash-lite", "gemini-3.8-flash", "gemini-4-hydrogen"]

config = types.GenerateContentConfig(
    system_instruction="You are Jarvis, a sharp and concise personal assistant. Reply briefly and naturally.",
    tools=[get_current_time, open_website, open_app],
)

def make_chat(model_name: str):
    return client.chats.create(model=model_name, config=config)

current_model_idx = 0
chat = make_chat(MODELS[current_model_idx])

def ask_jarvis(prompt: str) -> str:
    global current_model_idx, chat
    for i in range(len(MODELS)):
        try:
            response = chat.send_message(prompt)
            return response.text
        except ServerError as e:
            if e.code == 503 and i < len(MODELS) - 1:
                current_model_idx = (current_model_idx + 1) % len(MODELS)
                chat = make_chat(MODELS[current_model_idx])
                print(f"[Switching to {MODELS[current_model_idx]} due to high demand...]")
                continue
            return "Server abhi busy hai, thodi der baad try karo."