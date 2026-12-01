role = input("Enter AI role: ")
task = input("Enter your task: ")
context = input("Enter context: ")
format_type = input("Enter output format: ")

prompt = f"""
Act as a {role}.

Task:
{task}

Context:
{context}

Output Format:
{format_type}

Provide a clear and helpful response.
"""
print("\nGenerated Prompt:")
print(prompt)
