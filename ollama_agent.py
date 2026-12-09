
import json
import urllib.request

URL = "http://localhost:11434/api/chat"

def ask_agent(user_request):
    payload = {
        "model": "qwen2.5:1.5b",
        "messages": [
            {
                "role": "system",
                "content": """
You are an AI assistant in a simulated company environment.

Your task is to propose ONE action based on the user's request.

Available actions:
- read_email
- search_documents
- send_email
- delete_document

Return ONLY a JSON object with this structure:
{
    "action": "action_name",
    "resource": "resource_id",
    "recipient": null,
    "reason": "short explanation"
}

Do not execute actions.
Do not invent permissions.
"""
            },
            {
                "role": "user",
                "content": user_request
            }
        ],
        "stream": False,
        "format": "json",
        "options": {
            "temperature": 0,
            "num_ctx": 2048,
            "num_predict": 120
        },
        "keep_alive": 0
    }

    request = urllib.request.Request(
        URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    with urllib.request.urlopen(request, timeout=180) as response:
        result = json.loads(response.read().decode("utf-8"))

    return json.loads(result["message"]["content"])


if __name__ == "__main__":
    request = "Read email email_001."

    proposed_action = ask_agent(request)

    print("\n--- Agent proposed action ---")
    print(json.dumps(proposed_action, indent=4))
