
import requests
import json
import os
import math

# Model configuration
CHAT_MODEL = "llama3.2:1b"
EMBED_MODEL = "nomic-embed-text"

MEMORY_FILE = "day27_memory.json"

# Similarity threshold
SIMILARITY_THRESHOLD = 0.35

# Connect to Ollama
session = requests.Session()
session.trust_env = False


# Convert text into an embedding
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

    if len(vector1) != len(vector2):
        raise ValueError("Embedding dimensions do not match.")

    dot_product = sum(
        a * b for a, b in zip(vector1, vector2)
    )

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
def add_memory(memories, fact):

    embedding = get_embedding(fact)

    memory = {
        "fact": fact,
        "embedding": embedding
    }

    memories.append(memory)

    save_memory(memories)

    print("Memory saved successfully!")


# Search relevant memories
def search_memory(memories, question):

    question_embedding = get_embedding(question)

    results = []

    for memory in memories:

        score = cosine_similarity(
            question_embedding,
            memory["embedding"]
        )

        if score >= SIMILARITY_THRESHOLD:

            results.append({
                "fact": memory["fact"],
                "score": score
            })

    results.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    return results[:3]


# Generate an answer using retrieved memories
def ask_ai(question, relevant_memories):

    context = "\n".join(
        item["fact"] for item in relevant_memories
    )

    if not context:
        context = "No relevant saved memories were found."

    prompt = f"""
    Answer the user's question using the available context.

    Available context:
    {context}

    User question:
    {question}

    If the context does not contain the answer,
    clearly say that you do not have enough saved information.
    """

    response = session.post(
        "http://localhost:11434/api/chat",
        json={
            "model": CHAT_MODEL,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "stream": False
        },
        timeout=180
    )

    response.raise_for_status()

    return response.json()["message"]["content"]


# Main program
memories = load_memory()

print("Context-Aware AI Assistant Started!")

print("Commands:")
print("add - Save a new memory")
print("exit - Close the assistant")

while True:

    command = input("\nEnter command (add/ask/exit): ").strip().lower()

    if command == "exit":

        print("Goodbye!")
        break

    elif command == "add":

        fact = input("Enter a fact to remember: ").strip()

        if fact:
            add_memory(memories, fact)

    elif command == "ask":

        question = input("Ask your question: ").strip()

        if question:

            relevant_memories = search_memory(
                memories,
                question
            )

            print("\nRelevant memories found:", len(relevant_memories))

            answer = ask_ai(
                question,
                relevant_memories
            )

            print("\nAI:", answer)

    else:

        print("Invalid command. Try add, ask, or exit.")
