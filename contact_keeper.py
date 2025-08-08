contacts=[]
#add contacts
def add_contact():
    name=input("Enter name:")
    phone=input("Enter Phone Number:")
    email=input("Enter email:")
    contacts.append({"name":name,"phone":phone,"email":email})
    print("Contact added successfully!")
#display all contacts
def display_contacts():
    if not contacts:
        print("No contacts found.")
        return
    for contact in contacts:
        print(f"Name:{contact['name']},Phone:{contact['phone']},Email:{contact['email']}")
#search contact
def search_contacts():
    name=input("Enter name to search")
    for contact in contacts:
        if contact["name"].lower()==name.lower():
            print(f"Name:{contact['name']},Phone:{contact['phone']},Email:{contact['email']}")
            return
    print("Contact not found.")

#Delete contacts
def delete_contacts():
    name=input("Enter name to delete:")
    for contact in contacts:
        if contact["name"].lower()==name.lower():
            contacts.remove(contact)
            print("Contact Delete successfully")
            return
    print("Contact not found.")

#Main menu
def main():
    while True:
        print("\n1.Add Contact\n2.Display Contact\n3.Search Contact\n4.Delete Contact\n5.Exit")
        choice=input("Enter choice:")
        if choice=='1':
            add_contact()
        elif choice=='2':
            display_contacts()
        elif choice=='3':
            search_contacts()
        elif choice=='4':
            delete_contacts()
        elif choice=='5':
            print("Goodbye!")
            break
        else:
            print("Invalid choice,try again.")


main()
