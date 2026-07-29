class Contact:
    def __init__(self,name,number):
        self.name = name
        self.number = number
    
    def show(self):
        print(self.name,"phone no:",self.number)

class ContactBook:
    def __init__(self):
        self.contacts = []

    def search_contact(self,contact_name):
        for contact in self.contacts:
            if contact_name == contact.name:
                return contact
        return None

    def add_contact(self,contact):
        found_contact = self.search_contact(contact.name)
        if found_contact:
            print("Name already exist")
        else:
            self.contacts.append(contact)
            print("contact added successfully...")
        
    def show_contact(self):
        for contact in self.contacts:
            contact.show()

    def remove_contact(self,contact_name):
        found_contact = self.search_contact(contact_name)
        if found_contact:
            self.contacts.remove(found_contact)
            print("Contact deleted successfully...")
        else:
            print("Contact not found")

    def save_file(self):
        with open("practicefile.txt","w") as f:
            for contact in self.contacts:
                f.write(contact.name + ":" + str(contact.number)+"\n")
            print("File saved successfully...")

    def load_file(self):
        try:
            with open("practicefile.txt","r") as file:
                for line in file:
                    line = line.strip()
                    name,number = line.split(":")
                    contact = Contact(name,int(number))
                    self.contacts.append(contact)
        except FileNotFoundError:
            print("File not found")

class MenuBook:
    def __init__(self,contact_book):
        self.contact_book = contact_book

    def menu(self):
        while True:
            print("MENU:---\n1.Show contact\n2.Add contact\n3.Search contact\n4.Remove contact\n5.Save file\n6.Exit")

            try:
                choice = int(input("Enter choice: "))
            except ValueError:
                print("Invalid")
                continue

            if choice == 1:
                self.contact_book.show_contact()

            elif choice == 2:
                name = input("Enter name:")
                number = int(input("Enter phonr number:"))
                contact = Contact(name,number)
                self.contact_book.add_contact(contact)

            elif choice == 3:
                contact_name = input("Enter name:")
                found_contact = self.contact_book.search_contact(contact_name)
                if found_contact:
                    found_contact.show()
                else:
                    print("Contact not found")

            elif choice == 4:
                contact_name = input("Enter name:")
                self.contact_book.remove_contact(contact_name)
            
            elif choice == 5:
                self.contact_book.save_file()

            elif choice == 6:
                break

            else:
                print("Invalid choice")

contact_book = ContactBook()
contact_book.load_file()

menu = MenuBook(contact_book)
menu.menu()