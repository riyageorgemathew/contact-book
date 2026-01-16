''' Contact book'''

def menu():
    print("1. Add Contact")
    print("2. View All Contacts")
    print("3. Search Contact")
    print("4. Exit\n")

def add_contacts(book):
    name = input("Enter name: ")
    phone = input("Enter phone: ")
    book[name.lower()] = phone
    print("Contact added!\n")

def view_contacts(book):
    if book == {}:
        print("No contacts yet!\n")
    else:
        for keys,values in book.items():
            print(f"Name: {keys.capitalize()} | Phone: {values}")

def search_contacts(book):
    name = input("Enter name to search: ")
    name = name.lower()
    if name in book:
        print(f"Name: {name.capitalize()} | Phone: {book[name]}",end = "\n")
    elif name not in book:
        print("Not found!\n")

def main():
    book = {}
    while True:
        menu()
        option = int(input("Choose option: "))
        if option == 1:
            add_contacts(book)
        elif option == 2:
            view_contacts(book)
        elif option == 3:
            search_contacts(book)
        elif option == 4:
            break

if __name__ == "__main__":
    main()