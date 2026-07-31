def length_converter():
    print("\nLength Converter")
    print("1. Meters to Kilometers")
    print("2. Kilometers to Meters")

    choice = input("Choose option: ")

    if choice == "1":
        meters = float(input("Enter meters: "))
        print(f"{meters} meters = {meters / 1000} kilometers")

    elif choice == "2":
        km = float(input("Enter kilometers: "))
        print(f"{km} kilometers = {km * 1000} meters")

    else:
        print("Invalid choice")


def weight_converter():
    print("\nWeight Converter")
    print("1. Kilograms to Grams")
    print("2. Grams to Kilograms")

    choice = input("Choose option: ")

    if choice == "1":
        kg = float(input("Enter kilograms: "))
        print(f"{kg} kg = {kg * 1000} grams")

    elif choice == "2":
        grams = float(input("Enter grams: "))
        print(f"{grams} grams = {grams / 1000} kg")

    else:
        print("Invalid choice")


def temperature_converter():
    print("\nTemperature Converter")
    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")

    choice = input("Choose option: ")

    if choice == "1":
        c = float(input("Enter Celsius: "))
        f = (c * 9 / 5) + 32
        print(f"{c}°C = {f:.2f}°F")

    elif choice == "2":
        f = float(input("Enter Fahrenheit: "))
        c = (f - 32) * 5 / 9
        print(f"{f}°F = {c:.2f}°C")

    else:
        print("Invalid choice")


while True:
    print("\n===== UNIT CONVERTER =====")
    print("1. Length")
    print("2. Weight")
    print("3. Temperature")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        length_converter()

    elif choice == "2":
        weight_converter()

    elif choice == "3":
        temperature_converter()

    elif choice == "4":
        print("Thank you for using Unit Converter!")
        break

    else:
        print("Invalid choice! Please try again.")