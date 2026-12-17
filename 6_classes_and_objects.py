class Book:

	def __init__(self,bookid, title, author, price):
		self.bookid = bookid
		self.title = title 
		self.author = author 
		self.price = price 


	def get_details(self):
		self.bookid = int(input("Enter Book ID: "))
		self.title = input("Title: ")
		self.author = input("Author: ")
		self.price = float(input("Price: "))

	def display_details(self):
		print("Book ID: ", self.bookid)
		print("Title: ", self.title)
		print("Author: ", self.author)
		print("Price: ", self.price)


class Library:

	def __init__(self):
		self.books = []

	def addBook(self):
		book = Book(0,"#","#",0.0)
		book.get_details()
		self.books.append(book)
		print("Book added in the Library")

	def searchBook(self):
		search_title = input("Enter the title of the book to search: ")

		for book in self.books:
			if search_title.lower() == book.title.lower():
				print("Book found...")
				print("_________________\n")
				book.display_details()
				print("\n___________________\n")
				return 
		print("Book not found....")

	def displayAllBooks(self):

		if len(self.books) == 0:
			print("Sorry! Library is empty..")

		for book in self.books:
			print("__________________________\n")
			book.display_details()
			print("__________________________")


lib1 = Library()

while True:
	choice = int(input("Enter the number to perform, if you want to: \n 1. Add Book \n 2. Search Book 3. Display All Books\nLet us know: "))

	if choice == 1:
		lib1.addBook()
	elif choice == 2:
		lib1.searchBook()
	elif choice == 3:
		lib1.displayAllBooks()
	else:
		print("Invalid choice Try again...\n")


