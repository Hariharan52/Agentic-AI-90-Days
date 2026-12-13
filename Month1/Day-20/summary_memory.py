import requests
import os
import json

# Ollama API configuration
url = "http://localhost:11434/api/chat"

session = requests.Session()
session.trust_env = False

memory_file = "conversation.json"

MAX_MESSAGES = 10
KEEP_MESSAGES = 4

#Load Previous Memory
if os.path.exists(memory_file):

    with open(memory_file,"r") as file:
        saved_data = json.load(file) 

    #Load summary & messages
    if isinstance(saved_data, dict):
        summary = saved_data.get("summary","")
        messages = saved_data.get("messages", [])

    else:

        summary = ""
        messages = []

else:
    summary = ""
    messages = []

# Save summary and conversation

def save_memory():

    memory_data = {
        "summary":summary,
        "messages":messages
    }

    with open(memory_file,"w") as file:
        json.dump(memory_data, file, indent=4)

#Generate summary of older messages
def summarize_conversation(older_messages):

    global summary

    conversation_text = ""

    for message in older_messages:

        conversation_text += (
            message["role"] + ": " +
            message["content"] + "\n"
        )

    prompt = f"""
    Previous Summary:
    {summary}

    New Conversation:
    {conversation_text}

    Create an updated summary.
    Preserve important facts, user preferences,
    goals and ongoing topics.
    Keep it short and clear.
    Do not invent information.
    """
    data = {
        "model": "llama3.2:1b",
        "messages":[{
            "role":"user",
            "content":prompt
        }],
        "stream": False
    }

    response = session.post(
        url,
        json=data,
        timeout=180
    )

    response.raise_for_status()

    result = response.json()

    summary = result["message"]["content"]

# Start assistant
print("Summary Memory AI Assistant Started!")
print("Type 'exit' to stop.")
print("Type 'clear' to reset memory.")

while True:

    user_input = input("\nYou: ").strip()

    if user_input.lower() == "exit":
        print("AI Assistant: Goodbye!")
        break

    if user_input.lower() == "clear":

        messages.clear()
        summary = ""

        save_memory()

        print("Conversation memory cleared!")
        continue

    if not user_input:
        continue

    messages.append(
        {
            "role":"user",
            "content":user_input
        }
    )
    # Include summary as context

    context_messages = []

    if summary:

        context_messages.append({
            "role":"system",
            "content":"Previous conversation summary: " + summary
        })

    context_messages.extend(messages)

    data = {
        "model": "llama3.2:1b",
        "messages": context_messages,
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

        messages.append({
            "role":"assistant",
            "content":ai_reply
        })

        # Summarize older messages

        if len(messages) > MAX_MESSAGES:

            old_messages = messages[:-KEEP_MESSAGES]

            summarize_conversation(old_messages)

            messages = messages[-KEEP_MESSAGES:]

        save_memory()

        print("\nAI Assistant:", ai_reply)

        print("Recent messages:", len(messages))

    except (requests.exceptions.RequestException, ValueError, KeyError) as error:

        # Remove unanswered user message
        if messages and messages[-1]["role"] == "user":
            messages.pop()

        print("Error:", error)
