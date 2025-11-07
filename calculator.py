def calculator():
    print("🧮 Simple Calculator")
    
    try:
        num1 = float(input("Enter the first number: "))
        num2 = float(input("Enter the second number: "))
    except ValueError:
        print("❌ Invalid input. Please enter numeric values.")
        return

    print("\nChoose an operation:")
    print(" + for addition")
    print(" - for subtraction")
    print(" * for multiplication")
    print(" / for division")

    operation = input("Enter your choice: ").strip()

    if operation == '+':
        result = num1 + num2
        print(f"✅ Result: {num1} + {num2} = {result}")
    elif operation == '-':
        result = num1 - num2
        print(f"✅ Result: {num1} - {num2} = {result}")
    elif operation == '*':
        result = num1 * num2
        print(f"✅ Result: {num1} * {num2} = {result}")
    elif operation == '/':
        if num2 == 0:
            print("❌ Error: Division by zero is not allowed.")
        else:
            result = num1 / num2
            print(f"✅ Result: {num1} / {num2} = {result}")
    else:
        print("❌ Invalid operation selected.")

if __name__ == "__main__":
    calculator()
