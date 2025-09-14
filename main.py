# name: (Kogee Dozier)
# Class: (CIS261)
# Lab: 
# Country List Program

countries = {
    "US": "United States",
    "CA": "Canada",
    "IN": "India"
}

def show_menu():
    print("The Country List Program")
    print("COMMAND MENU")
    print("view - View a country")
    print("add  - Add a country")
    print("del  - Delete a country")
    print("exit - Exit program")

def main():
    while True:
        command = input("Command: ").strip().lower()

        if command == "view":
            code = input("Enter country code: ").strip().upper()
            if code in countries:
                print(f"Country name: {countries[code]}")
            else:
                print(f"{code} not found.")

        elif command == "add":
            code = input("Enter country code: ").strip().upper()
            name = input("Enter country name: ").strip()
            countries[code] = name
            print(f"{name} was added.")

        elif command == "del":
            code = input("Enter country code: ").strip().upper()
            if code in countries:
                name = countries.pop(code)
                print(f"{name} was deleted.")
            else:
                print(f"{code} not found.")

        elif command == "exit":
            print("Bye!")
            break

        else:
            print("Not a valid command. Please try again.")

if __name__ == "__main__":
    show_menu()
    main()
