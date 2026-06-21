# Unit Converter Tool

print("===== UNIT CONVERTER TOOL =====")

while True:
    print("\nChoose Conversion Type")
    print("1. Length")
    print("2. Weight")
    print("3. Temperature")
    print("4. Exit")

    choice = input("Enter your choice (1-4): ")

    # Length Converter
    if choice == "1":
        print("\nLength Conversion")
        print("1. Kilometers to Meters")
        print("2. Meters to Kilometers")

        option = input("Choose option: ")

        if option == "1":
            km = float(input("Enter length in Kilometers: "))
            meters = km * 1000
            print("Result =", meters, "Meters")

        elif option == "2":
            meters = float(input("Enter length in Meters: "))
            km = meters / 1000
            print("Result =", km, "Kilometers")

        else:
            print("Invalid Option!")

    # Weight Converter
    elif choice == "2":
        print("\nWeight Conversion")
        print("1. Kilograms to Grams")
        print("2. Grams to Kilograms")

        option = input("Choose option: ")

        if option == "1":
            kg = float(input("Enter weight in Kilograms: "))
            grams = kg * 1000
            print("Result =", grams, "Grams")

        elif option == "2":
            grams = float(input("Enter weight in Grams: "))
            kg = grams / 1000
            print("Result =", kg, "Kilograms")

        else:
            print("Invalid Option!")

    # Temperature Converter
    elif choice == "3":
        print("\nTemperature Conversion")
        print("1. Celsius to Fahrenheit")
        print("2. Fahrenheit to Celsius")

        option = input("Choose option: ")

        if option == "1":
            celsius = float(input("Enter Temperature in Celsius: "))
            fahrenheit = (celsius * 9/5) + 32
            print("Result =", fahrenheit, "Fahrenheit")

        elif option == "2":
            fahrenheit = float(input("Enter Temperature in Fahrenheit: "))
            celsius = (fahrenheit - 32) * 5/9
            print("Result =", celsius, "Celsius")

        else:
            print("Invalid Option!")

    # Exit
    elif choice == "4":
        print("Thank you for using Unit Converter Tool!")
        break

    else:
        print("Invalid Choice! Please try again.")