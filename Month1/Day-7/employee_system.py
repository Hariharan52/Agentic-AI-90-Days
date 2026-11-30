import json

FILE_NAME = "employees.json"


class Employee:
    def __init__(self, name, emp_id, salary):
        self.name = name
        self.emp_id = emp_id
        self.salary = salary

    def display_details(self):
        print(
            f"Name: {self.name}, "
            f"ID: {self.emp_id}, "
            f"Salary: {self.salary}"
        )

    def to_dict(self):
        return {
            "name": self.name,
            "emp_id": self.emp_id,
            "salary": self.salary
        }


def save_employees(employees):
    with open(FILE_NAME, "w") as file:
        json.dump(employees, file, indent=4)


def load_employees():
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Invalid JSON file. Starting with empty records.")
        return []


def display_employees(employees):
    if not employees:
        print("No employee records found.")
        return

    for emp in employees:
        print(
            f"Name: {emp['name']}, "
            f"ID: {emp['emp_id']}, "
            f"Salary: {emp['salary']}"
        )


def main():
    employees = load_employees()

    while True:
        print("\n--- Employee Management System ---")
        print("1. Add Employee")
        print("2. Display Employees")
        print("3. Show Employees Earning Above 30000")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            name = input("Enter employee name: ")

            try:
                emp_id = int(input("Enter employee ID: "))
                salary = float(input("Enter salary: "))

                if salary < 0:
                    raise ValueError("Salary cannot be negative.")

                employee = Employee(name, emp_id, salary)
                employees.append(employee.to_dict())

                save_employees(employees)
                print("Employee added successfully!")

            except ValueError as error:
                print("Invalid input:", error)

        elif choice == "2":
            display_employees(employees)

        elif choice == "3":
            high_salary = [
                emp for emp in employees
                if emp["salary"] > 30000
            ]

            display_employees(high_salary)

        elif choice == "4":
            print("Thank you!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
