# Simple Calculator Program (runs until user stops)

while True:
    # Step 1: Ask the user to enter first number
    num1 = float(input("Enter the first number: "))

    # Step 2: Ask the user to enter second number
    num2 = float(input("Enter the second number: "))

    # Step 3: Show operation choices to the user
    print("\nChoose an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("Type 'q' to quit")

    # Step 4: Take the user's choice
    choice = input("Enter your choice (+, -, *, / or q to quit): ")

    # Step 5: Exit if user wants to quit
    if choice == 'q':
        print("Calculator closed. Goodbye! 👋")
        break  # stops the loop

    # Step 6: Perform calculation based on user's choice
    if choice == '+':
        result = num1 + num2
        print("Result:", result)

    elif choice == '-':
        result = num1 - num2
        print("Result:", result)

    elif choice == '*':
        result = num1 * num2
        print("Result:", result)

    elif choice == '/':
        if num2 != 0:   # To avoid division by zero
            result = num1 / num2
            print("Result:", result)
        else:
            print("Error: Cannot divide by zero!")

    else:
        print("Invalid choice! Please enter +, -, * , / or q")
    
    print("---------------------------\n")  # neat separation
