from functools import reduce

employees = [
    {"name": "Alice", "salary": 50000},
    {"name": "Bob", "salary": 60000},
    {"name": "Charlie", "salary": 70000},
    {"name": "David", "salary": 80000},
    {"name": "Eve", "salary": 90000}   
]

salaries = [emp["salary"] for emp in employees]

updated_salaries = list(map(lambda salary: salary * 1.10, salaries))

high_paid_emplyees = list(filter(lambda emp: emp["salary"] > 60000, employees))

total_salary = reduce(lambda a, b: a + b, salaries)

average_salary = total_salary / len(salaries)

print("Employess Salary Report:")

print("\nOriginal Salaries:", salaries)
print("Updated salaries:", updated_salaries)

print("\nHigh Paid Emplyess")

for emp in high_paid_emplyees:
    print(f"{emp['name']}: {emp['salary']}")

print("\nTotal Salary:", total_salary)
print("Average Salary:", average_salary)
