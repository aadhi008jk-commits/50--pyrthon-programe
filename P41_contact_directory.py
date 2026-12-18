# P41 - Contact directory
def main():
    contacts = {}
    while True:
        print("\n1.Add  2.Search  3.Update  4.Remove  5.Display  6.Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            name = input("Name: ").strip()
            phone = input("Phone: ").strip()
            if name and phone:
                contacts[name] = phone
                print("Contact saved.")
            else:
                print("Name and phone cannot be empty.")
        elif choice == "2":
            name = input("Name to search: ").strip()
            print(contacts.get(name, "Contact not found."))
        elif choice == "3":
            name = input("Name to update: ").strip()
            if name in contacts:
                contacts[name] = input("New phone: ").strip()
                print("Updated.")
            else:
                print("Contact not found.")
        elif choice == "4":
            name = input("Name to remove: ").strip()
            print("Removed." if contacts.pop(name, None) is not None else "Contact not found.")
        elif choice == "5":
            for name, phone in sorted(contacts.items()):
                print(name, ":", phone)
        elif choice == "6":
            break
        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
