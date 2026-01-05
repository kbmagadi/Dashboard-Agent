import requests

OLLAMA_URL = "http://localhost:11434/api/generate"

def ask_llm(user_query: str, context: dict) -> str:
    prompt = f"""
You are a BI assistant.
Use ONLY the provided data to answer.

User question:
{user_query}

Data:
{context}

Explain clearly in business terms.
"""

    payload = {
        "model": "mistral",
        "prompt": prompt,
        "stream": False
    }

    r = requests.post(OLLAMA_URL, json=payload)
    return r.json()["response"]
