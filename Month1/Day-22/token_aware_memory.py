import tiktoken

# Create tokenizer
encoding = tiktoken.get_encoding("cl100k_base")

# Maximum token budget
MAX_TOKENS = 30

#Conversation messages
messages = [
    {
        "role": "user",
        "content": "Hello, I am learning Agentic AI and Python."
    },
    {
        "role": "assistant",
        "content": "That's great! Python is useful for building AI applications."
    },
    {
        "role": "user",
        "content": "Explain what an LLM is in simple words."
    },
    {
        "role": "assistant",
        "content": "An LLM is an AI model trained to understand and generate human language."
    },
    {
        "role": "user",
        "content": "What is conversation memory?"
    },
    {
        "role": "assistant",
        "content": "Conversation memory allows an AI assistant to use previous messages as context."
    }
]

# Count tokens

def count_tokens(messages):

    total_tokens = 0

    for message in messages:

        text = message["role"] + " " + message["content"]

        tokens = encoding.encode(text)

        total_tokens += len(tokens)

    return total_tokens

# Manage conversation history
def manage_context(messages):

    while count_tokens(messages) > MAX_TOKENS:

        if len(messages) <= 1:
            break

        removed_messages = messages.pop(0)

        print("Removed older messages: ", removed_messages["role"])

    return messages

# Display original token usage
print("Original messages:", len(messages))

print("Original tokens:", count_tokens(messages))

# Manage context

messages = manage_context(messages)

# Display optimized conversation
print("\nAfter Context Management")

print("Remaining messages:", len(messages))

print("Remaining tokens:", count_tokens(messages))


