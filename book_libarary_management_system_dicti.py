library = {}


def add_book(library):
	print("Please enter the following details: ")
	book_id = int(input("Book ID: "))
	title = input("Title: ")
	author = input("Author: ")

	if book_id in library:
		print("Book already exist in library")
	else:
		library[book_id] = {
			"title" : title,
			"author" : author,
			"available" : True
		}
	print(library)


def display_books(library):

	print("\n Available books: ")
	for book_id, book in library.items():
		if book["available"] == True:
			print("\n__________________________")
			print("Book ID: ", book_id)
			print("Title: ", book["title"])
			print("Author: ", book["author"])
			print("____________________________")
	


def borrow_book(library):

	book_id = int(input("Enter book id to borrow: "))

	if book_id in library:
		if library[book_id]["available"] == True:
			library[book_id]["available"] = False
			print("Book borrowed successfully....")
		else: 
			print("Book already borrowed and not available at this moment.")

def return_book(library):

	book_id = int(input("Enter book id to return: "))

	if book_id in library:
		if library[book_id]["available"] == False:
			library[book_id]["available"] = True
			print("Book Retruned successfully...")
		else:
			print("Book is already in the library")






while True:
	print("\n----------------LIBRARY MANGEMENT SYSTEM-----------------\n")

	print("Please choose what do you want to do:")
	print("1. Add a new book")
	print("2. Display Available books")
	print("3. Borrow a book")
	print("4. Return a book")
	print("5. Exit")

	choice = int(input("Please enter the number which you want to perform: "))

	if choice == 1:
		add_book(library)
	elif choice == 2:
		display_books(library)
	elif choice == 3:
		borrow_book(library)
	elif choice == 4:
		return_book(library)
	elif choice == 5:
		print("\n LIBRARY MANGEMENT SYSTEM EXITED.....")
		break
	else:
		print("Invalid choice, Please try again.")