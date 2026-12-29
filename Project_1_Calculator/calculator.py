# Project 1: Simple Calculator
# CodeOrbit Tech Internship
# Developed by Zoha Shaikh

# Display calculator heading
print("==============================")
print("      SIMPLE CALCULATOR")
print("==============================")
# Repeat calculations until the user exits
while True:
    # Display available operations
    print("\nChoose an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Exit")
    # Get the user's operation choice
    choice = input("Enter your choice (1-5): ")
    # Exit the calculator
    if choice == "5":
        print("Thank you for using the calculator!")
        break
    # Validate operation choice
    if choice not in ("1", "2", "3", "4"):
        print("Invalid choice! Please try again.")
        continue
    # Accept and validate numeric input
    try:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
    except ValueError:
        print("Invalid input! Please enter numbers only.")
        continue
    # Perform addition
    if choice == "1":
        result = num1 + num2
        print("Result:", result)
    # Perform subtraction
    elif choice == "2":
        result = num1 - num2
        print("Result:", result)
    # Perform multiplication
    elif choice == "3":
        result = num1 * num2
        print("Result:", result)
    # Perform division and handle division by zero
    elif choice == "4":
        try:
            result = num1 / num2
            print("Result:", result)
        except ZeroDivisionError:
            print("Error: Cannot divide by zero!")
        
    print("------------------------------")
