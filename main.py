import calculator


def main():
    print("===== PYTHON CALCULATOR =====")

    while True:
        print("\nSelect an operation:")
        print("1. Addition (+)")
        print("2. Subtraction (-)")
        print("3. Multiplication (*)")
        print("4. Division (/)")
        print("5. Modulus (%)")
        print("0. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "0":
            print("Thank you for using the calculator!")
            break

        operations = {
            "1": calculator.add,
            "2": calculator.subtract,
            "3": calculator.multiply,
            "4": calculator.divide,
            "5": calculator.modulus,
        }

        if choice not in operations:
            print("Invalid choice. Please try again.")
            continue

        try:
            num1 = float(input("Enter first number: "))
            num2 = float(input("Enter second number: "))

            result = operations[choice](num1, num2)

            print(f"\nResult: {result}")

        except ValueError:
            print("Invalid input. Please enter numeric values.")

        except ZeroDivisionError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
