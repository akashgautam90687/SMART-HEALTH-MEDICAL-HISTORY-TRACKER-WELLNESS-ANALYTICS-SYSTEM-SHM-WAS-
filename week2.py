while True:
    print("\n1. Add Patient")
    print("2. View Patient")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        print("Patient Added")
    elif choice == "2":
        print("Displaying Patient")
    elif choice == "3":
        print("Exiting...")
        break
    else:
        print("Invalid Choice")