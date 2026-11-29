class Employee:

    def __init__(self, name, emp_id, salary):
        self.name = name
        self.emp_id = emp_id
        self.salary = salary

    def display_details(self):
        print("\nEmployee Name: ", self.name)
        print("Employee ID: ", self.emp_id)
        print("Employee Salary: ", self.salary)

    def calculate_bonus(self):
        bonus = self.salary * 0.1
        return bonus


class Manager(Employee):

    def __init__(self, name, emp_id, salary, dep):
        super().__init__(name, emp_id, salary)
        self.dep = dep

    def display_details(self):
        super().display_details()
        print("Department: ", self.dep)



employee = Employee("Hari", 101, 25000)

manager = Manager("Arun", 102, 50000, "IT")

employee.display_details()
print("Employee Bonus: ", employee.calculate_bonus())

manager.display_details()
print("Manager Bonus: ", manager.calculate_bonus())


