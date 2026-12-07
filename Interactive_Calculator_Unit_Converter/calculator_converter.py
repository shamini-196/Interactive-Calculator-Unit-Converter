
# PROJECT 01: INTERACTIVE CALCULATOR & UNIT CONVERTER
# InternCircle Python Programming Internship

# Function to get valid numerical input
def get_number(message):
    while True:
        try:
            number = float(input(message))
            return number
        except ValueError:
            print("Invalid input! Please enter a valid number.")


# Function for arithmetic operations
def calculator():
    print("\n--- BASIC CALCULATOR ---")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")

    while True:
        choice = input("Choose an operation (1-4): ")

        if choice in ["1", "2", "3", "4"]:
            break
        else:
            print("Invalid choice! Enter a number from 1 to 4.")

    num1 = get_number("Enter first number: ")
    num2 = get_number("Enter second number: ")

    if choice == "1":
        print("Result:", num1 + num2)

    elif choice == "2":
        print("Result:", num1 - num2)

    elif choice == "3":
        print("Result:", num1 * num2)

    elif choice == "4":
        if num2 == 0:
            print("Error! Division by zero is not allowed.")
        else:
            print("Result:", num1 / num2)


# Function for distance conversion
def distance_converter():
    print("\n--- DISTANCE CONVERTER ---")
    print("1. Kilometres to Miles")
    print("2. Miles to Kilometres")

    while True:
        choice = input("Choose conversion (1-2): ")

        if choice in ["1", "2"]:
            break
        else:
            print("Invalid choice! Enter 1 or 2.")

    value = get_number("Enter distance: ")

    if choice == "1":
        result = value * 0.621371
        print("Distance in miles:", round(result, 2))

    else:
        result = value / 0.621371
        print("Distance in kilometres:", round(result, 2))


# Function for temperature conversion
def temperature_converter():
    print("\n--- TEMPERATURE CONVERTER ---")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")

    while True:
        choice = input("Choose conversion (1-2): ")

        if choice in ["1", "2"]:
            break
        else:
            print("Invalid choice! Enter 1 or 2.")

    value = get_number("Enter temperature: ")

    if choice == "1":
        result = (value * 9 / 5) + 32
        print("Temperature in Fahrenheit:", round(result, 2))

    else:
        result = (value - 32) * 5 / 9
        print("Temperature in Celsius:", round(result, 2))


# Function for currency conversion
def currency_converter():
    print("\n--- CURRENCY CONVERTER ---")
    print("1. INR to USD")
    print("2. USD to INR")
    print("3. INR to EUR")
    print("4. EUR to INR")

    while True:
        choice = input("Choose conversion (1-4): ")

        if choice in ["1", "2", "3", "4"]:
            break
        else:
            print("Invalid choice! Enter 1 to 4.")

    amount = get_number("Enter amount: ")

    # Illustrative fixed rates, not live exchange rates
    if choice == "1":
        result = amount / 85
        print("Amount in USD:", round(result, 2))

    elif choice == "2":
        result = amount * 85
        print("Amount in INR:", round(result, 2))

    elif choice == "3":
        result = amount / 100
        print("Amount in EUR:", round(result, 2))

    elif choice == "4":
        result = amount * 100
        print("Amount in INR:", round(result, 2))


# Main menu function
def main():
    while True:
        print("\n================================")
        print(" INTERACTIVE CALCULATOR")
        print("       & UNIT CONVERTER")
        print("================================")
        print("1. Basic Calculator")
        print("2. Distance Converter")
        print("3. Temperature Converter")
        print("4. Currency Converter")
        print("5. Exit")

        choice = input("Enter your choice (1-5): ")

        if choice == "1":
            calculator()

        elif choice == "2":
            distance_converter()

        elif choice == "3":
            temperature_converter()

        elif choice == "4":
            currency_converter()

        elif choice == "5":
            print("Thank you for using the application!")
            print("Goodbye!")
            break

        else:
            print("Invalid choice! Please enter a number from 1 to 5.")


# Start the application
if __name__ == "__main__":
    main()
