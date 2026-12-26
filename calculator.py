def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a number, like 5 or 3.14.")

def divide(a,b):
    if b==0:
        return "Error: Cannot divide by zero."
    return a/b

def celcius_to_fahrenheit(c):
    return (c * 9/5) + 32

def main():
    while True:
        print("\n1] Add 2]Subtract 3]Multiply 4]Divide 5]Celcius to Fahrenheit 6]Kilometers to Miles 7]Kilograms to Pounds 8]Exit")
        choice = input("Choose an option from 1 to 8: ").strip()
        if choice == '8':
            print("Exiting the calculator. Goodbye!")
            break
        if choice in ['1', '2', '3', '4']:
            num1 = read_number("Enter First Number: ")
            num2 = read_number("Enter Second Number: ")

            if choice == '1':
                print(f"Result: {num1 + num2}")
            elif choice == '2':
                print(f"Result: {num1 - num2}")
            elif choice == '3':
                print(f"Result: {num1 * num2}")
            elif choice == '4':
                result = divide(num1, num2)
                print(f"Result: {result}")
            
        elif choice == '5':
            print(f"Result: {celcius_to_fahrenheit(read_number('Enter temperature in Celsius: '))} °F")
        elif choice == '6':
            km = read_number("Enter distance in kilometers: ")
            miles = km * 0.621371
            print(f"Result: {miles} miles")
        elif choice == '7':
            kg = read_number("Enter weight in kilograms: ")
            pounds = kg * 2.20462
            print(f"Result: {pounds} pounds")
        else:
            print("Invalid choice. Please select a valid option from 1 to 8.")

if __name__ == "__main__":
    main()
