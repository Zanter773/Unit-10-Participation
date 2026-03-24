from pathlib import Path

path = Path('C:/Users/natha/.vscode/Week10/guest_book.txt')

guest_list = ""
while True:
    guest = input("What is the name of the guest? Type quit to end. ")
    if guest == "quit":
        break;
    else:
        guest_list += guest + '\n'

path.write_text(guest_list)    
