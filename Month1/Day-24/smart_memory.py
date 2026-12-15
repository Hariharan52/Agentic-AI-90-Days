
import requests
import json
import os

# Configuration
MODEL = "llama3.2:1b"
MEMORY_FILE = "conversation.json"
KEEP_MESSAGES = 4

# Store memory
summary = ""
messages = []

# Create session
session = requests.Session()
session.trust_env = False


# Load previous memory
def load_memory():

    global summary, messages

    if os.path.exists(MEMORY_FILE):

        with open(MEMORY_FILE, "r", encoding="utf-8") as file:

            data = json.load(file)

        summary = data.get("summary", "")
        messages = data.get("messages", [])


# Save memory
def save_memory():

    data = {
        "summary": summary,
        "messages": messages
    }

    with open(MEMORY_FILE, "w", encoding="utf-8") as file:

        json.dump(data, file, indent=4)


# Generate summary
def summarize_messages(old_messages):

    global summary

    conversation = ""

    for message in old_messages:

        conversation += (
            message["role"] + ": " +
            message["content"] + "\n"
        )

    prompt = f"""
    Previous summary:
    {summary}

    New conversation:
    {conversation}

    Create a short summary containing important facts
    and useful conversation context.
    """

    response = session.post(
        "http://localhost:11434/api/chat",
        json={
            "model": MODEL,
            "messages": [
                {"role": "user", "content": prompt}
            ],
            "stream": False
        },
        timeout=180
    )

    response.raise_for_status()

    summary = response.json()["message"]["content"]


# Manage memory
def manage_memory():

    global messages

    if len(messages) > KEEP_MESSAGES:

        old_messages = messages[:-KEEP_MESSAGES]

        summarize_messages(old_messages)

        messages = messages[-KEEP_MESSAGES:]


# Start assistant
load_memory()

print("Smart Memory AI Assistant Started!")
print("Type 'exit' to stop.")
print("Type 'clear' to reset memory.")

while True:

    user_input = input("\nYou: ").strip()

    if user_input.lower() == "exit":
        save_memory()
        print("AI: Goodbye!")
        break

    if user_input.lower() == "clear":

        summary = ""
        messages = []

        if os.path.exists(MEMORY_FILE):
            os.remove(MEMORY_FILE)

        print("AI: Memory cleared!")
        continue

    messages.append({
        "role": "user",
        "content": user_input
    })

    try:

        # Manage conversation memory
        manage_memory()

        # Prepare AI context
        context = []

        if summary:
            context.append({
                "role": "system",
                "content": "Conversation summary: " + summary
            })

        context.extend(messages)

        # Send request to Ollama
        response = session.post(
            "http://localhost:11434/api/chat",
            json={
                "model": MODEL,
                "messages": context,
                "stream": False
            },
            timeout=180
        )

        response.raise_for_status()

        ai_reply = response.json()["message"]["content"]

        print("\nAI:", ai_reply)

        messages.append({
            "role": "assistant",
            "content": ai_reply
        })

        # Save updated memory
        save_memory()

    except requests.exceptions.RequestException as error:

        print("Connection error:", error)

    except (KeyError, ValueError) as error:

        print("Response error:", error)
