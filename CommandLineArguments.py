#import argparse → Import the tool.
#add_argument() → Tell Python what arguments to expect.
#parse_args() → Receive and organize arguments.
#args.name → Access a particular argument.
#for optional arguments aDD -- in front of argument name

# Import argparse module
import argparse

# Check if this file is running directly
if __name__ == "__main__":

    # Create an ArgumentParser object
    parser = argparse.ArgumentParser()

    # Define command line arguments
    parser.add_argument("number1", help="first number")
    parser.add_argument("number2", help="second number")
    parser.add_argument("operation", help="operation")

    # Receive and process command line arguments
    args = parser.parse_args()

    # Print the received arguments
    print(args.number1)
    print(args.number2)
    print(args.operation)

    # Convert string arguments into integers
    n1 = int(args.number1)
    n2 = int(args.number2)

    # Initialize result
    result = None

    # Perform addition
    if args.operation == "add":
        result = n1 + n2

    # Perform subtraction
    elif args.operation == "subtract":
        result = n1 - n2

    # Perform multiplication
    elif args.operation == "multiply":
        result = n1 * n2

    # Perform division
    elif args.operation == "divide":
        if n2 != 0:
            result = n1 / n2
        else:
            print("Cannot divide by zero!")

    # Handle invalid operations
    else:
        print("Invalid operation!")

    # Display final result
    if result is not None:
        print("Result:", result)
