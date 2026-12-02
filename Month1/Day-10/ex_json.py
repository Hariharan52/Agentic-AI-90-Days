import json

employee = {
    "name": "Hari",
    "age": 22,
    "role": "Process Analyst",
    "skills": ["Python", "Java", "AI"]
}

#Convert Python to JSON

json_data = json.dumps(employee, indent=4)

print("JSON Data:")
print(json_data)

#Convert JSON to Python

python_data = json.loads(json_data)

print("\nEmployee Name:", python_data["name"])
print("Employee Skills:", python_data["skills"])

