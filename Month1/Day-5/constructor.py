class Student:

    def __init__(self,name,age):
        self.name = name
        self.age = age

    def display(self):
        print("Name: ", self.name)
        print("Age: ",self.age)



Student1 = Student("Hari", 23)
Student2 = Student("Ravi", 25) 

Student1.display()
Student2.display()