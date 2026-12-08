
import requests

url = "http://localhost:11434/api/chat"

session = requests.Session()
session.trust_env = False

print("AI Assistant Started!")
print("Type 'exit' to stop.")

while True:

    user_input = input("\nYou: ").strip()

    if user_input.lower() == "exit":
        print("AI Assistant: Goodbye!")
        break

    if not user_input:
        continue

    data = {
        "model": "llama3.2:1b",
        "messages": [
            {
                "role": "user",
                "content": user_input
            }
        ],
        "stream": False
    }

    try:
        print("\nThinking...")

        response = session.post(
            url,
            json=data,
            timeout=180
        )

        response.raise_for_status()

        result = response.json()

        print("\nAI Assistant:", result["message"]["content"])

    except requests.exceptions.RequestException as error:
        print("Connection error:", error)
