import json


def calculate_total(quantity, price):
    return quantity * price


def greet_user(name):
    return f"Hello {name}! Welcome to Agentic AI."


def get_course_duration():
    return "90 Days"

#Tool registry
tools = {
    "calculator":calculate_total,
    "greeting":greet_user,
    "course_duration":get_course_duration
}

#Simulated AI tool call
tool_call = {
    "tool":"calculator",
    "arguments":{
        "quantity":5,
        "price":40
    }
}

# Convert JSON-like data into Python
tool_name = tool_call["tool"]
arguments = tool_call["arguments"]

#Execute selected tool

if tool_name in tools:
    result = tools[tool_name](**arguments)
    print("Tool Result:", result)

else:
    print("Tools not found!")
