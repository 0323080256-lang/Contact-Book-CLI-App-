# Using List, dicts, sets
# Build: Contact Book CLI App (add/ search contacts)

Contact_Book = {
    'Contact 1': 'Name: John / Number: +233555618712',
    'Contact 2': 'Name: Sam  / Number: +234555618745',
    'Contact 3': 'Name: Emma / Number: +254555618775',
}

def display_menu():
    print("\nContact info: ")
    for i, key in enumerate(Contact_Book, start=1):
        print(f"  {i}. {key}")
    print(" a. Add contact ")
    print(" q. Quit ")


while True:
    display_menu()
    choice = input("Choose to proceed (number/a / q)\n").strip().lower()
    # choose 'q' to exit or quit (making use of the break keyword)
    if choice == 'q' :
        print(" Goodbye !!")
        break
    # choose 'a' to add to contact book
    if choice == 'a':
        new_contact = input("Please input the new contact" \
        " via this format: Name: Stephanie / Number: +255555618712): \n").strip()
        if new_contact:
            # stores the increment of the contact (next_index)
            next_index = len(Contact_Book) +1 
            # added to the contact book
            Contact_Book[f'Contant {next_index}'] = new_contact
            #shows the new contact added number 
            print(f"Contact Added {next_index}. ")
        else :
            print("No contact added, try again")
        continue

    if choice.isdigit():
        idx = int(choice)
        key = f'Contact {idx}'
        if key in Contact_Book:
            print(Contact_Book[key])
        else:
            print(f"{key} not found in the contact book, add via the 'a' option")
        continue
    
    print("Invalid option, please try again!!")


