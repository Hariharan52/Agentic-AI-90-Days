def calculate_total(q, p):
    return q * p

def greet_user(name):
    return f"Hello {name}!"

tools = {
    "calculator": calculate_total,
    "greeting": greet_user
}

#Access a function from a dictionary

result = tools["calculator"](5,20)

print("Result:", result)