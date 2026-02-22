# ASSIGNMENT 3 – Functions & Dictionaries
# Contact Book Application

contacts = {}

def add_contact():
    name = input("Enter name to add: ").strip()
    phone = input("Enter phone number: ").strip()

    if name in contacts:
        print("Contact already exists.")
    else:
        contacts[name] = phone
        print(f"{name} added successfully.")

def update_contact():
    name = input("Enter name to update: ").strip()

    if name in contacts:
        new_phone = input("Enter new phone number: ").strip()
        contacts[name] = new_phone
        print(f"{name} updated successfully.")
    else:
        print("Contact not found.")

def delete_contact():
    name = input("Enter name to delete: ").strip()

    if name in contacts:
        contacts.pop(name)
        print(f"{name} deleted successfully.")
    else:
        print("Contact not found.")

def list_contacts():
    if not contacts:
        print("No contacts saved.")
    else:
        print("\n--- Contact List ---")
        for name, phone in contacts.items():
            print(f"{name} : {phone}")

while True:
    print("\n===== CONTACT BOOK MENU =====")
    print("1. Add Contact")
    print("2. Update Contact")
    print("3. Delete Contact")
    print("4. List Contacts")
    print("0. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_contact()
    elif choice == "2":
        update_contact()
    elif choice == "3":
        delete_contact()
    elif choice == "4":
        list_contacts()
    elif choice == "0":
        print("Exiting Contact Book. Goodbye!")
        break
    else:
        print("Invalid option. Please choose 0–4.")