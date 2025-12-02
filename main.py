import functions

contacts = []
file = "contacts.txt"

try:
    functions.txt.read(file,contacts)
except FileNotFoundError:
    functions.txt.write(file,contacts)
except:
    print("We are solving the problems")

print(contacts)

while True:
    try:
        system = int(input("1 - Add a contact\n2 - Show list\n3 - Update a contact\n4 - Remove a contact\n5 - Quit\nWhat do you want to do? "))
        if system < 1 or system > 5:
            print("Enter a valid value\n")
        else:
            if system == 1:
                contact_name = input("Enter the name of the contact: ").lower()
                while True:
                    contact_number = int(input("Enter the number of the contact: "))
                    if contact_number < 0:
                        print("Enter a valid number\n")
                    else:
                        break
                functions.contacts.add(contacts,contact_name,contact_number)
            elif system == 2:
                if functions.verifications.not_empthy(contacts):
                    functions.contacts.show(contacts)
            elif system == 3:
                if functions.verifications.not_empthy(contacts):
                    contact_name = input("Enter the name of the contact: ").lower()
                    search, i = functions.verifications.search(contacts,"name",contact_name)
                    if search:
                        while True:
                            contact_number = int(input("Enter the new number of the contact: "))
                            if contact_number < 0:
                                print("Enter a valid number\n")
                            else:
                                break
                        functions.contacts.update(contacts,contact_number,i)
                    else:
                        print(i)
            elif system == 4:
                if functions.verifications.not_empthy(contacts):
                    contact_name = input("Enter the name of the contact: ").lower()
                    search, i = functions.verifications.search(contacts,"name",contact_name)
                    if search:
                        functions.contacts.remove(contacts,i)
                    else:
                        print(i)
            else:
                functions.txt.write(file,contacts)
                break
    except:
        print("Enter a valid value\n")