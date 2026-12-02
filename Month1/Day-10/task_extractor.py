import json

task = {
    "task_name": "Learn Agentic AI",
    "duration_days": 90,
    "daily_hours": 3,
    "tools": ["Python", "Ollama", "LangChain"],
    "completed": False
}

json_data = json.dumps(task, indent=4)

print("Generated JSON:")
print(json_data)

data = json.loads(json_data)

print("\nTask Details")
print("Task:", data["task_name"])
print("Duration:", data["duration_days"], "days")
print("Daily Hours:", data["daily_hours"])
print("Tools:", data["tools"])
print("Completed:", data["completed"])