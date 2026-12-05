
import json
import requests


# TOOL 1: Calculator
def calculate_total(quantity, price):
    return quantity * price


# TOOL 2: Greeting
def greet_user(name):
    return f"Hello {name}! Welcome to your Smart Assistant."


# TOOL 3: External API
def get_post(post_id):
    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"

    try:
        response = requests.get(url, timeout=15)
        response.raise_for_status()

        data = response.json()

        return {
            "title": data["title"],
            "body": data["body"]
        }

    except requests.exceptions.RequestException:
        return {"error": "Unable to fetch post."}


# TOOL REGISTRY
tools = {
    "calculator": calculate_total,
    "greeting": greet_user,
    "get_post": get_post
}


print("===== SMART ASSISTANT =====")
print("1. Calculator")
print("2. Greeting")
print("3. Fetch API Post")

choice = input("\nSelect your option: ")

# SIMULATED TOOL CALL
if choice == "1":

    quantity = int(input("Enter quantity: "))
    price = int(input("Enter price: "))

    tool_call = {
        "tool": "calculator",
        "arguments": {
            "quantity": quantity,
            "price": price
        }
    }

elif choice == "2":

    name = input("Enter your name: ")

    tool_call = {
        "tool": "greeting",
        "arguments": {
            "name": name
        }
    }

elif choice == "3":

    post_id = int(input("Enter post ID (1-100): "))

    if not 1 <= post_id <= 100:
        print("Invalid post ID!")
        raise SystemExit

    tool_call = {
        "tool": "get_post",
        "arguments": {
            "post_id": post_id
        }
    }

else:
    print("Invalid option!")
    raise SystemExit


# JSON REPRESENTATION
json_data = json.dumps(tool_call, indent=4)
print("\nTool Call:")
print(json_data)


# TOOL EXECUTION
tool_name = tool_call["tool"]
arguments = tool_call["arguments"]

result = tools[tool_name](**arguments)

print("\nAssistant Result:")
print(result)
