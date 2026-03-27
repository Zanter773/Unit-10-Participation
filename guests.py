"""
Questions:
1. Why do we have to batch up all names and then write them to the file?
2. Could we write to the file one at a time using path.text_write?
3. Why would we want to write one name at a time instead of batching them all up?
"""

"""
Responses
1. We have to batch up all the names up as path.text_write is a destructive edit. That
means that if I add something in, it would destroy what was currently in the file to 
replace it with whatever I chose to add in.
2. Unless you want to get rid of everything in the file prior, no. As stated in the
last response, path.text_write is destructive and would get rid of everything else in
the file.
3. I can't really think of a good reason to write one at a time instead of batching.
Batching seems to be more efficent and cleaner overall.
"""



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