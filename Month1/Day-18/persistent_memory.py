import requests
import json
import os

url = "http://localhost:11434/api/chat"

session = requests.Session()
session.trust_env = False

memory_file = "conversation.json"

if os.path.exists(memory_file):

    with open(memory_file, "r") as file:
        messages = json.load(file)

else:
    messages = []

def save_memory():

    with open(memory_file, "w") as file:
        json.dump(messages, file, indent=4)

print("Persistent Memory AI Assistant Started!")
print("Type 'exit' to stop.")
print("Type 'clear' to delete memory.")

while True:

    user_input = input("\nYou: ").strip()

    if user_input.lower() == "exit":
        print("AI Assistant: Goodbye!")
        break

    if user_input.lower() == "clear":
        messages.clear()
        save_memory()

        print("Conversation memory cleared!")
        continue

    if not user_input:
        continue

    messages.append({
        "role":"user",
        "content":user_input
    })

    data = {
        "model":"llama3.2:1b",
        "messages":messages,
        "stream":False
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

        ai_reply = result["message"]["content"]

        messages.append({
            "role":"assistant",
            "content":ai_reply
        })

        save_memory()

        print("\nAI Assistant:", ai_reply)

        print("Messages stored:", len(messages))

    except requests.exceptions.RequestException as error:

        messages.pop()

        print("Connection error:", error)