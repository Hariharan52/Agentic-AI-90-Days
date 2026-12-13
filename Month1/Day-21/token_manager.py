import tiktoken

# Create tokenizer
encoding = tiktoken.get_encoding("cl100k_base")

#Conversation Messages

messages = [
    {
        "role": "user",
        "content": "Hello, I am learning Agentic AI."
    },
    {
        "role": "assistant",
        "content": "That's great! Let's learn step by step."
    },
    {
        "role": "user",
        "content": "What is a context window?"
    }
]

#count tokens

def count_tokens(messages):

    total_tokens = 0

    for message in messages:

        text = message["role"] + " " + message["content"]

        tokens = encoding.encode(text)

        total_tokens += len(tokens)

    return total_tokens

#Display token usage
total = count_tokens(messages)

print("Conversation Token Manager")

print("Total Messages:", len(messages))

print("Total Tokens:", total)

#Set token limit

MAX_TOKEN = 50

if total > MAX_TOKEN:

    print("Token limit is exceeded!!!")

else:

    print("Token limit is within range.")