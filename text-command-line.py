lines = []



def display_lines(lines):
	for i in range(len(lines)):
		print(f"{i+1}: {lines[i]}")

# a- adding a line function 
def add_a_line(lines):
	while True:
		text = input("Add a line: ")

		if text == "#":
			break
		lines.append(text)

#d - delete a line function
def delete_line(lines):
	while True:
		num = int(input("Enter the line number you want to delete: "))

		if num<1:
			print("Invalid line number..")
		elif num > len(lines):
			print("Exceeded line number...")
		else:
			break
	del lines[num-1]

#f - find a line function

def find_line(lines):
    choice = input("\nIf you like to find the line in case sensitivity, \n press 1 or in non-case sensitivity, press 2: ")
    
    find = input("Please tell us the line you want to find: ")
    found = []
    if choice == "1":
    	for i in range(len(lines)):
        	if find in lines[i]:
                found.append(i)

    elif choice == "2":
    	for i in range(len(lines)):
        	if find.lower() in lines[i].lower():
            	found.append(i)

    print(found)
    		


#r - replace a line function 

def find_replace(lines):
	search = input("Enter the string to find: ")
	replacing = input("Enter the string you want to REPLACE with: ")

	for i in range(len(lines)):
		lines[i] = lines[i].replace(search, replacing)

#p - copy paste function

def copy_paste(lines):
    start = int(input("Start line number: "))
    end = int(input("End line number: "))
    text = ""
    for i in range(start-1, end):
        text = text+ lines[i]

    lines.append(text.strip())

#c clear All function

def clear_all(lines):
	lines.clear()






print("----------WELCOME TO TEXT EDITOR--------------\n")

while True:
    display_lines(lines)

    command = input("Choose following\n a (add a new line)\n d (delete line)\n r ( Replace line) \nf( Find line) \np(copy and paste), \nc (Clear all), \nq (Quit): ")

    if command == "a":
        add_a_line(lines)
    elif command == "d":
        delete_line(lines)
    elif command == "r":
        replace_line(lines)
    elif command == "f":
        find_line(lines)
    elif command == "p":
        copy_paste(lines)
    elif command == "c":
        clear_all(lines)
    elif command == "q":
        break
    else:
        print("Invalid command.")