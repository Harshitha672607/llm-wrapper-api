from app.core.config import settings
import requests

def call_ollama(model: str, messages: list):
    payload = {
        "model": model,
        "messages": messages,
        "stream": False
    }
    ollama_url = settings.OLLAMA_URL.rstrip("/") + "/api/chat"

    try:
        resp = requests.post(ollama_url, json=payload, timeout=200)
        resp.raise_for_status()
        data = resp.json()
        if "message" in data:
            return data["message"].get("content", "")
        elif "messages" in data:
            return data["messages"][0].get("content", "")
        elif "response" in data:
            return data["response"]
        else:
            return ""
    except Exception as e:
        print("Ollama call failed:", e)
        raise
