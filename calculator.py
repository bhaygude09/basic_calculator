def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y != 0:
        return x / y
    else:
        return "Error! Division by zero."

while True:
    operation = input("Choose an operation: add, subtract, multiply, divide or quit: ").lower()
    if operation in ['add', 'subtract', 'multiply', 'divide']:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        
        if operation == 'add':
            print(f"Answer: {add(num1, num2)}")
        elif operation == 'subtract':
            print(f"Answer: {subtract(num1, num2)}")
        elif operation == 'multiply':
            print(f"Answer: {multiply(num1, num2)}")
        elif operation == 'divide':
            print(f"Answer: {divide(num1, num2)}")
    elif operation == 'quit':
        break
    else:
        print("Unknown operation")