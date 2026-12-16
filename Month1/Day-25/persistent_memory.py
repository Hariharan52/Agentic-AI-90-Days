
import requests
import json
import os

# Configuration
MODEL = "llama3.2:1b"
MEMORY_FILE = "memory.json"
KEEP_MESSAGES = 6

# Persistent facts and recent conversation
facts = []
messages = []

# Create session
session = requests.Session()
session.trust_env = False


# Load saved memory
def load_memory():

    global facts, messages

    if os.path.exists(MEMORY_FILE):

        with open(MEMORY_FILE, "r", encoding="utf-8") as file:

            data = json.load(file)

        facts = data.get("facts", [])

        messages = data.get("messages", [])


# Save memory
def save_memory():

    data = {
        "facts": facts,
        "messages": messages
    }

    with open(MEMORY_FILE, "w", encoding="utf-8") as file:

        json.dump(data, file, indent=4)


# Extract important facts
def extract_facts(conversation):

    global facts

    prompt = f"""
    Extract important personal facts from this conversation.

    Only extract facts that are clearly stated.
    Return the result as a JSON array of short strings.

    Example:
    ["User is learning Python", "User is interested in Agentic AI"]

    If there are no important facts, return an empty array.

    Conversation:
    {conversation}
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

    result = response.json()["message"]["content"]

    # Extract JSON array from AI response
    start = result.find("[")
    end = result.rfind("]")

    if start != -1 and end != -1:

        extracted = json.loads(result[start:end + 1])

        for fact in extracted:

            if isinstance(fact, str) and fact not in facts:

                facts.append(fact)


# Retrieve saved facts
def retrieve_memory():

    if not facts:
        return "No saved facts available."

    return "\n".join(facts)


# Send message to AI
def ask_ai(user_input):

    global messages

    memory_context = retrieve_memory()

    context = [
        {
            "role": "system",
            "content": (
                "Use these saved facts when relevant:\n"
                + memory_context
            )
        }
    ]

    context.extend(messages)

    context.append({
        "role": "user",
        "content": user_input
    })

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

    return response.json()["message"]["content"]


# Start assistant
load_memory()

print("Persistent Memory AI Assistant Started!")
print("Type 'exit' to stop.")
print("Type 'memory' to view saved facts.")
print("Type 'clear' to reset memory.")

while True:

    user_input = input("\nYou: ").strip()

    if user_input.lower() == "exit":

        save_memory()

        print("AI: Goodbye!")
        break

    if user_input.lower() == "clear":

        facts = []
        messages = []

        if os.path.exists(MEMORY_FILE):
            os.remove(MEMORY_FILE)

        print("AI: Memory cleared!")
        continue

    if user_input.lower() == "memory":

        print("\nSaved Facts:")

        for fact in facts:
            print("-", fact)

        continue

    try:

        # Get AI response
        ai_reply = ask_ai(user_input)

        print("\nAI:", ai_reply)

        # Store conversation
        messages.append({
            "role": "user",
            "content": user_input
        })

        messages.append({
            "role": "assistant",
            "content": ai_reply
        })

        # Keep recent messages
        messages = messages[-KEEP_MESSAGES:]

        # Extract facts from conversation
        conversation = (
            "User: " + user_input +
            "\nAssistant: " + ai_reply
        )

        extract_facts(conversation)

        # Save updated memory
        save_memory()

    except requests.exceptions.RequestException as error:

        print("Connection error:", error)

    except (KeyError, ValueError) as error:

        print("Response error:", error)
