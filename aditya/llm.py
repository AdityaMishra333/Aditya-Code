import requests
from aditya.changeModel import models

MODEL = models

def chat(messages, tools):
    response = requests.post("http://localhost:11434/api/chat",
                             json={"model": MODEL, "messages": messages, "tools": tools,
                                   "stream": False, "think": False,
                                   "options": {"num_ctx": 16384, "temperature": 0.1}})
    data = response.json()
    if "error" in data:
        raise Exception("Ollama error: " + data["error"])
    return data["message"]
