while True:

    print("\n===== UNIT CONVERTER =====")

    print("1. Kilometres to Miles")
    print("2. Miles to Kilometres")
    print("3. Celsius to Fahrenheit")
    print("4. Fahrenheit to Celsius")
    print("5. Kilograms to Pounds")
    print("6. Metres to Feet")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "7":
        print("Thank you!")
        break

    try:

        if choice == "1":

            km = float(input("Enter kilometres: "))
            print("Miles:", km * 0.621371)

        elif choice == "2":

            miles = float(input("Enter miles: "))
            print("Kilometres:", miles * 1.60934)

        elif choice == "3":

            c = float(input("Enter Celsius: "))
            print("Fahrenheit:", (c * 9/5) + 32)

        elif choice == "4":

            f = float(input("Enter Fahrenheit: "))
            print("Celsius:", (f - 32) * 5/9)

        elif choice == "5":

            kg = float(input("Enter kilograms: "))
            print("Pounds:", kg * 2.20462)

        elif choice == "6":

            m = float(input("Enter metres: "))
            print("Feet:", m * 3.28084)

        else:

            print("Invalid choice!")

    except ValueError:

        print("Please enter a valid number!")
