import requests
import json
import os
import math

# Configuration
CHAT_MODEL = "llama3.2:1b"
EMBED_MODEL = "nomic-embed-text"
MEMORY_FILE = "semantic_memory.json"
SIMILARITY_THRESHOLD = 0.35
TOP_K = 3

# Ollama connection
session = requests.Session()
session.trust_env = False


# Generate embeddings
def get_embedding(text):
    response = session.post(
        "http://localhost:11434/api/embed",
        json={
            "model": EMBED_MODEL,
            "input": text
        },
        timeout=180
    )

    response.raise_for_status()

    data = response.json()

    return data["embeddings"][0]


# Calculate cosine similarity
def cosine_similarity(vector1, vector2):
    dot_product = sum(a * b for a, b in zip(vector1, vector2))

    magnitude1 = math.sqrt(sum(a * a for a in vector1))
    magnitude2 = math.sqrt(sum(b * b for b in vector2))

    if magnitude1 == 0 or magnitude2 == 0:
        return 0

    return dot_product / (magnitude1 * magnitude2)


# Load saved memories
def load_memory():
    if os.path.exists(MEMORY_FILE):
        with open(MEMORY_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    return []


# Save memories
def save_memory(memories):
    with open(MEMORY_FILE, "w", encoding="utf-8") as file:
        json.dump(memories, file, indent=4)


# Add a new memory
def add_memory(memories, text):
    embedding = get_embedding(text)

    memory = {
        "text": text,
        "embedding": embedding
    }

    memories.append(memory)

    save_memory(memories)

    print("Memory saved successfully!")


# Search relevant memories
def search_memory(memories, query):
    query_embedding = get_embedding(query)

    results = []

    for memory in memories:
        score = cosine_similarity(
            query_embedding,
            memory["embedding"]
        )

        if score >= SIMILARITY_THRESHOLD:
            results.append({
                "text": memory["text"],
                "score": score
            })

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return results[:TOP_K]


# Ask the AI
def ask_ai(query, relevant_memories):
    context = "\n".join(
        memory["text"] for memory in relevant_memories
    )

    prompt = f"""
    Use the following memories to answer the question.

    Memories:
    {context}

    Question:
    {query}
    """

    response = session.post(
        "http://localhost:11434/api/chat",
        json={
            "model": CHAT_MODEL,
            "messages": [
                {"role": "user", "content": prompt}
            ],
            "stream": False
        },
        timeout=180
    )

    response.raise_for_status()

    data = response.json()

    return data["message"]["content"]


# Main program
memories = load_memory()

print("Semantic AI Memory Started!")
print("Commands: add, search, exit")

while True:
    command = input("\nEnter command: ").strip().lower()

    if command == "exit":
        print("Goodbye!")
        break

    elif command == "add":
        text = input("Enter memory: ").strip()

        if text:
            add_memory(memories, text)

    elif command == "search":
        query = input("Ask a question: ").strip()

        if query:
            relevant_memories = search_memory(memories, query)

            if relevant_memories:
                answer = ask_ai(query, relevant_memories)
                print("\nAI:", answer)
            else:
                print("No relevant memories found.")

    else:
        print("Invalid command. Try add, search, or exit.")