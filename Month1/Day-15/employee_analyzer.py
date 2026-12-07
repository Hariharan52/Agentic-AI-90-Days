
employees = [
    {
        "name": "Hari",
        "department": "IT",
        "salary": 25000
    },
    {
        "name": "Arun",
        "department": "HR",
        "salary": 30000
    },
    {
        "name": "Ravi",
        "department": "IT",
        "salary": 35000
    },
    {
        "name": "Kumar",
        "department": "Finance",
        "salary": 28000
    }
]

names = [emp["name"] for emp in employees]
print("Employee Names: ", names)

salaries = [emp["salary"] for emp in employees]
avg_salary = sum(salaries) / len(salaries)
print("Average Salary: ", avg_salary)

it_employees = [
    emp["name"]
    for emp in employees
    if emp["department"] == "IT"
]

print("IT Employees: ", it_employees)

def get_high_salary_employees(employees):
    
    result = []

    for emp in employees:
        if emp["salary"] >= 30000:
            result.append(emp["name"])

    return result

high_salary = get_high_salary_employees(employees)

print("High Salary Employees:", high_salary)

