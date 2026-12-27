def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")
def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return "Cannot divide by zero."
    return a / b
def km_to_miles(km):
    return km * 0.621371


def celsius_to_fahrenheit(c):
    return c * 9 / 5 + 32


def kg_to_pounds(kg):
    return kg * 2.20462
def main():
    while True:
        print("\n===== INTERACTIVE CALCULATOR =====")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Unit Conversion")
        print("6. Quit")

        choice = input("Choose an option: ")

        if choice == "6":
            print("Thank you! Goodbye!")
            break
        if choice in ("1", "2", "3", "4"):
            a = read_number("Enter first number: ")
            b = read_number("Enter second number: ")

            if choice == "1":
                print("Result:", add(a, b))

            elif choice == "2":
                print("Result:", subtract(a, b))

            elif choice == "3":
                print("Result:", multiply(a, b))

            elif choice == "4":
                print("Result:", divide(a, b))
            elif choice == "5":
                print("\n===== UNIT CONVERTER =====")
            print("1. Kilometres to Miles")
            print("2. Celsius to Fahrenheit")
            print("3. Kilograms to Pounds")

            conversion = input("Choose conversion: ")

            if conversion == "1":
                km = read_number("Enter kilometres: ")
                print("Miles:", km_to_miles(km))

            elif conversion == "2":
                c = read_number("Enter Celsius: ")
                print("Fahrenheit:", celsius_to_fahrenheit(c))

            elif conversion == "3":
                kg = read_number("Enter kilograms: ")
                print("Pounds:", kg_to_pounds(kg))

            else:
                print("Invalid conversion choice.")
if __name__ == "__main__":
   main()