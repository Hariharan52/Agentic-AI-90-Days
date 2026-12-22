
import requests
import ast
import operator
from datetime import datetime

# AI model configuration
MODEL = "llama3.2:1b"

# Connect to Ollama
session = requests.Session()
session.trust_env = False


# Tool 1: Get current date and time
def get_current_datetime():

    current_time = datetime.now()

    return current_time.strftime("%d-%m-%Y %I:%M:%S %p")


# Tool 2: Safe calculator
def calculate(expression):

    # Supported mathematical operations
    operations = {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: operator.truediv,
        ast.FloorDiv: operator.floordiv,
        ast.Mod: operator.mod,
        ast.Pow: operator.pow
    }

    # Convert expression into a Python syntax tree
    tree = ast.parse(expression, mode="eval")

    # Evaluate numbers and mathematical operations
    def evaluate(node):

        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return node.value

        if isinstance(node, ast.BinOp):

            left = evaluate(node.left)
            right = evaluate(node.right)

            operation = operations.get(type(node.op))

            if operation is None:
                raise ValueError("Unsupported mathematical operation.")

            return operation(left, right)

        raise ValueError("Invalid calculator expression.")

    return evaluate(tree.body)


# Tool 3: Ask the AI model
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

    data = response.json()

    return data["message"]["content"]


# Tool router
def select_tool(question):

    question_lower = question.lower().strip()

    if question_lower.startswith("calculate:"):

        expression = question.split(":", 1)[1].strip()

        return "calculator", expression

    elif "date" in question_lower or "time" in question_lower:

        return "datetime", question

    else:

        return "ai", question


# Main program
print("Multi-Tool AI Assistant Started!")

print("Available tools:")
print("1. Calculator")
print("2. Date and Time")
print("3. AI Assistant")

print("Type 'exit' to stop.")

while True:

    user_input = input("\nYou: ").strip()

    if user_input.lower() == "exit":

        print("AI: Goodbye!")
        break

    if not user_input:
        print("Please enter something.")
        continue

    try:

        selected_tool, tool_input = select_tool(user_input)

        print("\nSelected Tool:", selected_tool)

        if selected_tool == "calculator":

            result = calculate(tool_input)

            print("AI:", result)

        elif selected_tool == "datetime":

            result = get_current_datetime()

            print("AI: Current date and time:", result)

        elif selected_tool == "ai":

            result = ask_ai(tool_input)

            print("AI:", result)

    except Exception as error:

        print("Something went wrong:", error)
