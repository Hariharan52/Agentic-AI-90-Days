
import requests

url = "http://localhost:11434/api/chat"

session = requests.Session()
session.trust_env = False

# Store conversation history
messages = []

print("Memory AI Assistant Started!")
print("Type 'exit' to stop.")
print("Type 'clear' to reset conversation.")

while True:

    user_input = input("\nYou: ").strip()

    if user_input.lower() == "exit":
        print("AI Assistant: Goodbye!")
        break

    if user_input.lower() == "clear":
        messages.clear()
        print("Conversation memory cleared!")
        continue

    if not user_input:
        continue

    # Add user message to memory
    messages.append({
        "role": "user",
        "content": user_input
    })

    data = {
        "model": "llama3.2:1b",
        "messages": messages,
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

        ai_reply = result["message"]["content"]

        # Add AI response to memory
        messages.append({
            "role": "assistant",
            "content": ai_reply
        })

        print("\nAI Assistant:", ai_reply)

    except requests.exceptions.RequestException as error:
        # Remove the unanswered user message
        messages.pop()
        print("Connection error:", error)
