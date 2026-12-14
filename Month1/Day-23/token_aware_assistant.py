import requests
import tiktoken

# Create tokenizer
encoding = tiktoken.get_encoding("cl100k_base")

#Configuration

MODEL = "llama3.2:1b"
MAX_TOKENS = 100

# Store conversation history
messages = []

# Create requests session
session = requests.Session()
session.trust_env = False

# Count conversation tokens
def count_tokens(messages):

    total_tokens = 0

    for message in messages:

        text = message["role"] + " " + message["content"]

        tokens = encoding.encode(text)

        total_tokens += len(tokens)

    return total_tokens

#Manage conversation context
def manage_context(messages):

    while count_tokens(messages) > MAX_TOKENS:

        if len(messages) <= 1:
            break

        messages.pop()

    return messages

print("Token-Aware AI Assistant Started!")
print("Type 'exit' to stop.")
print("Type 'clear' to reset conversation.")

while True:

    user_input = input("\nYou: ").strip()

    if user_input.lower() == "exit":
        print("AI: Goodbye!")
        break

    if user_input.lower() == "clear":
        messages = []
        print("AI: Conversation cleared!")
        continue

    #Add user messages
    messages.append({
        "role":"user",
        "content": user_input
    })

    #Manage Token usage

    messages = manage_context(messages)

    print("Current tokens:", count_tokens(messages))

    try:

        response = session.post(
            "http://localhost:11434/api/chat",
            json = {
                "model": MODEL,
                "messages":messages,
                "stream":False
            },
            timeout=180
        )

        response.raise_for_status()

        ai_reply = response.json()["message"]["content"]

        print("\nAI:", ai_reply)

        #Store assistant response

        messages.append({
            "role":"assistant",
            "content":ai_reply
        })

        messages = manage_context(messages)

    
    except requests.exceptions.RequestException as error:

        print("Connection error:", error)

    except (KeyError, ValueError) as error:

        print("Response error:", error)    


        

