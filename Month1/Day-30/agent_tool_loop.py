
import requests
import json
import ast
import operator
from datetime import datetime

# Configuration
MODEL = "llama3.2:1b"
MAX_STEPS = 3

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


# General AI response
def ask_ai(messages):

    response = session.post(
        "http://localhost:11434/api/chat",
        json={
            "model": MODEL,
            "messages": messages,
            "stream": False
        },
        timeout=180
    )

    response.raise_for_status()

    return response.json()["message"]["content"]


# Ask LLM to select an action
def choose_action(messages):

    instructions = """
You are an AI assistant that selects tools.

Choose exactly one action.

Available actions:

1. calculator
   Use for mathematical calculations.
   Input must be a valid mathematical expression.

2. datetime
   Use for current date or time.
   Input must be an empty string.

3. final
   Use for general questions or when the tool result
   has already been provided.
   Input must contain the final answer.

Return ONLY valid JSON.

Example:
{"action": "calculator", "input": "100 / 5"}

"""

    decision_messages = [
        {"role": "system", "content": instructions}
    ] + messages

    response = session.post(
        "http://localhost:11434/api/chat",
        json={
            "model": MODEL,
            "messages": decision_messages,
            "stream": False,
            "format": "json"
        },
        timeout=180
    )

    response.raise_for_status()

    content = response.json()["message"]["content"]

    decision = json.loads(content)

    if not isinstance(decision, dict):
        raise ValueError("Invalid decision format")

    return decision


# Execute selected tool
def execute_tool(action, tool_input):

    if action == "calculator":
        return str(calculate(tool_input))

    elif action == "datetime":
        return get_datetime()

    else:
        raise ValueError("Unknown tool")


# Agent execution loop
def run_agent(user_question):

    messages = [
        {"role": "user", "content": user_question}
    ]

    # Detect mathematical questions using Python
    question_lower = user_question.lower()

    math_keywords = [
        "calculate",
        "divided",
        "multiply",
        "multiplied",
        "plus",
        "minus",
        "add",
        "subtract",
        "times",
        "percentage"
    ]

    is_math_question = any(
        keyword in question_lower
        for keyword in math_keywords
    )

    # Detect date and time questions
    time_keywords = [
        "date",
        "time",
        "today",
        "current time"
    ]

    is_time_question = any(
        keyword in question_lower
        for keyword in time_keywords
    )

    # Agent loop
    for step in range(MAX_STEPS):

        print("\nAgent Step:", step + 1)

        if step == 0 and is_math_question:
            decision = {
                "action": "calculator",
                "input": extract_expression(user_question)
            }

        elif step == 0 and is_time_question:
            decision = {
                "action": "datetime",
                "input": ""
            }

        else:
            decision = choose_action(messages)

        action = decision.get("action")
        tool_input = decision.get("input", "")

        print("Selected Action:", action)

        if action == "final":

            print("\nFinal Answer:", tool_input)
            return

        if action not in ["calculator", "datetime"]:
            raise ValueError("Unsupported action")

        tool_result = execute_tool(action, tool_input)

        print("Tool Result:", tool_result)

        # Send tool result back to the LLM
        messages.append({
            "role": "assistant",
            "content": json.dumps(decision)
        })

        messages.append({
            "role": "user",
            "content": (
                "The tool returned this result: "
                + tool_result
                + ". Now provide a clear final answer."
            )
        })

    print("\nAgent stopped: Maximum steps reached.")


# Extract a simple mathematical expression
def extract_expression(question):

    question = question.lower()

    replacements = {
        "multiplied by": "*",
        "multiply by": "*",
        "divided by": "/",
        "divide by": "/",
        "times": "*",
        "plus": "+",
        "minus": "-"
    }

    for word, symbol in replacements.items():
        question = question.replace(word, symbol)

    allowed_characters = "0123456789+-*/(). "

    expression = "".join(
        character
        for character in question
        if character in allowed_characters
    )

    expression = expression.strip()

    if not expression or not any(
        character.isdigit() for character in expression
    ):
        raise ValueError("Could not understand the calculation")

    return expression


# Main program
print("Day 30 - AI Agent Tool Loop")
print("Type 'exit' to stop.")

while True:

    question = input("\nYou: ").strip()

    if question.lower() == "exit":
        print("Agent: Goodbye!")
        break

    if not question:
        print("Please enter a question.")
        continue

    try:
        run_agent(question)

    except Exception as error:
        print("Error:", error)
