def calculate_total(quantity, price):
    return quantity * price

def greet_user(name):
    return f"Hello {name}!"

def course_duration():
    return "90 Days"

print("Available Tools")
print("1. Calculator")
print("2. Greetings")
print("3. Course Duration")

choice = int(input("\nSelect a tool(1/2/3): "))

if choice == 1:

    quantity = int(input("Enter quantity: "))
    price = int(input("Enter price: "))

    result = calculate_total(quantity, price)

    print("Total: ", result)

elif choice == 2:

    name = input("Enter your name: ")

    result = greet_user(name)

    print(result)

elif choice == 3:

    result = course_duration()

    print("Course Duration: ", result)


else:
    print("Invalid selection!") 