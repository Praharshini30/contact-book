class ContactBook:
    def __init__(self):
     
        self.contacts = {}

        self.phone_set = set()

    def __is_valid_phone(self, phone):
        return phone.isdigit() and len(phone) == 10

    def add_contact(self):
        print("\n--- Add Contact ---")
        name = input("Enter Name: ").strip()
        phone = input("Enter Phone (10 digits): ").strip()

        if name == "":
            print(" Name cannot be empty!")
            return

        if not self.__is_valid_phone(phone):
            print(" Invalid phone number!")
            return

        if phone in self.phone_set:
            print(" This phone number already exists!")
            return

   
        self.contacts[name] = phone
        self.phone_set.add(phone)

        print(" Contact added successfully!")

    def view_contacts(self):
        print("\n--- All Contacts ---")

        if len(self.contacts) == 0:
            print(" No contacts found!")
            return

  
        table = [["Name", "Phone"]]

        for name, phone in self.contacts.items():
            table.append([name, phone])

        
        for row in table:
            print(f"{row[0]:15} | {row[1]}")

    def search_contact(self):
        print("\n--- Search Contact ---")
        name = input("Enter Name to search: ").strip()

        if name in self.contacts:
            print(" Found:", name, "->", self.contacts[name])
        else:
            print(" Contact not found!")

    def delete_contact(self):
        print("\n--- Delete Contact ---")
        name = input("Enter Name to delete: ").strip()

        if name in self.contacts:
            phone = self.contacts[name]
            del self.contacts[name]
            self.phone_set.remove(phone)
            print(" Contact deleted successfully!")
        else:
            print(" Contact not found!")

    def menu(self):
        while True:
            print("\n====== CONTACT BOOK MENU ======")
            print("1. Add Contact")
            print("2. View Contacts")
            print("3. Search Contact")
            print("4. Delete Contact")
            print("5. Exit")

            choice = input("Enter choice (1-5): ").strip()

            if choice == "1":
                self.add_contact()
            elif choice == "2":
                self.view_contacts()
            elif choice == "3":
                self.search_contact()
            elif choice == "4":
                self.delete_contact()
            elif choice == "5":
                print(" Exiting... Bye!")
                break
            else:
                print(" Invalid choice! Try again.")


cb = ContactBook()
cb.menu()
