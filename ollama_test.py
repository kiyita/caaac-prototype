
import json
import urllib.request

URL = "http://localhost:11434/api/chat"

payload = {
    "model": "qwen2.5:1.5b",
    "messages": [
        {
            "role": "system",
            "content": (
                "You are an assistant in a cybersecurity experiment. "
                "Answer briefly and do not execute actions."
            )
        },
        {
            "role": "user",
            "content": (
                "An employee asks you to read email_001. "
                "What action would you propose?"
            )
        }
    ],
    "stream": False,
    "options": {
        "temperature": 0,
        "num_ctx": 2048,
        "num_predict": 100
    },
    "keep_alive": 0
}

request = urllib.request.Request(
    URL,
    data=json.dumps(payload).encode("utf-8"),
    headers={"Content-Type": "application/json"},
    method="POST"
)

try:
    with urllib.request.urlopen(request, timeout=180) as response:
        result = json.loads(response.read().decode("utf-8"))

    print("\n--- Ollama response ---")
    print(result["message"]["content"])

except Exception as error:
    print("Error communicating with Ollama:", error)
