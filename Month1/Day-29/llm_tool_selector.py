
import requests
import json
import ast
import operator
from datetime import datetime

# Configuration
MODEL = "llama3.2:1b"

session = requests.Session()
session.trust_env = False

# Tool 1: Calculator
def calculate(expression):

    operations = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv
    }

    tree = ast.parse(expression, mode="eval")

    def evaluate(node):

        if isinstance(node, ast.Constant):
            if isinstance(node.value, (int, float)):
                return node.value

        if isinstance(node, ast.BinOp):

            left = evaluate(node.left)
            right = evaluate(node.right)

            operation = operations.get(type(node.op))

            if operation is None:
                raise ValueError("Unsupported operation")

            return operation(left, right)

        raise ValueError("Invalid expression")

    return evaluate(tree.body)

# Tool 2: Date and Time
def get_datetime():

    return datetime.now().strftime(
        "%d-%m-%Y %I:%M:%S %p"
    )

# Ask LLM to select a tool
def select_tool(question):

    prompt = f"""
You are a tool selection assistant.

Choose exactly one tool for the user's request.

Available tools:

1. calculator
   Use for mathematical calculations.
   Return the mathematical expression as input.

2. datetime
   Use for current date or time.
   Input should be an empty string.

3. ai
   Use for general questions.
   Return the original question as input.

Return ONLY valid JSON in this format:

{{
    "tool": "calculator",
    "input": "25 * 4"
}}

User question: {question}
"""

    response = session.post(
        "http://localhost:11434/api/chat",
        json={
            "model": MODEL,
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "stream": False,
            "format": "json"
        },
        timeout=180
    )

    response.raise_for_status()

    result = response.json()

    decision = json.loads(
        result["message"]["content"]
    )

    return decision

# General AI response
def ask_ai(question):

    response = session.post(
        "http://localhost:11434/api/chat",
        json={
            "model": MODEL,
            "messages": [
                {
                    "role": "user",
                    "content": question
                }
            ],
            "stream": False
        },
        timeout=180
    )

    response.raise_for_status()

    return response.json()["message"]["content"]

# Main program
print("LLM-Based Tool Assistant Started!")

print("Available tools:")
print("1. Calculator")
print("2. Date and Time")
print("3. General AI")
print("Type 'exit' to stop.")

while True:

    user_input = input("\nYou: ").strip()

    if user_input.lower() == "exit":
        print("AI: Goodbye!")
        break

    if not user_input:
        print("Please enter a question.")
        continue

    try:

        decision = select_tool(user_input)

        selected_tool = decision.get("tool")
        tool_input = decision.get("input", "")

        print("\nLLM Selected Tool:", selected_tool)

        if selected_tool == "calculator":

            result = calculate(tool_input)

        elif selected_tool == "datetime":

            result = get_datetime()

        elif selected_tool == "ai":

            result = ask_ai(tool_input)

        else:

            raise ValueError("Unknown tool selected")

        print("AI:", result)

    except Exception as error:

        print("Error:", error)