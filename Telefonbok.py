import csv

# Filen där kontakterna sparas
file_name = "contacts.csv"


# Läser in alla kontakter från csv-filen
def load_contacts():
    contacts = []

    try:
        with open(file_name, "r", newline="") as file:
            reader = csv.reader(file)

            # Hoppar över rubrikerna
            next(reader, None)

            for row in reader:
                contacts.append(row)

    except FileNotFoundError:
        # Om filen inte finns startar programmet med en tom lista
        pass

    return contacts


# Sparar alla kontakter till csv-filen
def save_contacts(contacts):
    with open(file_name, "w", newline="") as file:
        writer = csv.writer(file)

        # Skriver rubrikerna
        writer.writerow(["Name", "Phone", "Address"])

        # Skriver alla kontakter
        for contact in contacts:
            writer.writerow(contact)


# Lägger till en ny kontakt
def add_contact(contacts):
    name = input("Name: ")
    phone = input("Phone number: ")
    address = input("Address: ")

    contacts.append([name, phone, address])

    save_contacts(contacts)

    print("Contact saved.\n")


# Visar alla kontakter sorterade A-Ö
def show_contacts(contacts):
    if len(contacts) == 0:
        print("No contacts found.\n")
        return

    # Sorterar efter namn
    sorted_contacts = sorted(contacts, key=lambda x: x[0].lower())

    print("\n--- Contacts ---")

    for contact in sorted_contacts:
        print(f"Name: {contact[0]}")
        print(f"Phone: {contact[1]}")
        print(f"Address: {contact[2]}")
        print("-------------------")

    print()


# Söker efter en kontakt
def search_contact(contacts):
    search = input("Search name: ")

    found = False

    for contact in contacts:
        if search.lower() in contact[0].lower():

            print(f"\nName: {contact[0]}")
            print(f"Phone: {contact[1]}")
            print(f"Address: {contact[2]}")
            print("-------------------")

            found = True

    if not found:
        print("Contact not found.\n")


# Läser in kontakterna när programmet startar
contacts = load_contacts()


# Menyn körs tills användaren väljer att avsluta
while True:

    print("===== PHONE BOOK =====")
    print("1. Add contact")
    print("2. Show contacts")
    print("3. Search contact")
    print("4. Exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_contact(contacts)

    elif choice == "2":
        show_contacts(contacts)

    elif choice == "3":
        search_contact(contacts)

    elif choice == "4":
        print("Program closed.")
        break

    else:
        print("Invalid choice.\n")