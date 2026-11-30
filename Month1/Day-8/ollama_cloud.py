import os

from ollama import Client

#Read API key
api_key = os.getenv("OLLAMA_API_KEY")

if not api_key:
    raise ValueError("API key not found!")

#Connect to Ollama Cloud
client = Client(
    host="https://ollama.com",
    headers={
        "Authorization": f"Bearer {api_key}"
    }
)

#Sends a Request to AI
response = client.chat(
    model="gemma4:31b",
    messages=[
        {
            "role": "user",
            "content": "Explain Python inheritance in simple words."
        }
    ]
)

#Display AI response
print("\nAI Response:")
print(response.message.content)