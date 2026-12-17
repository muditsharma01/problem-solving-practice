class Item:

	def __init__(self,itemName, price, quantity):
		self.itemName = itemName
		self.price = price 
		self.quantity = quantity

	def getDetails(self):
		print("_______________________\n")
		self.itemName = input("Item Name: ")
		self.price = float(input("Price: "))
		self.quantity = int(input("Quantity: "))

	def calculate_total(self):
		print("Total cost of the item is: ", self.price * self.quantity)


class Cart:

	def __init__(self):
		self.items = []

	def add_item(self):
		addItem = input("Please enter the name of the item you want to add: ")
		self.items.append(addItem)
		print("_____________________\n")
		print("Your updated cart is: ", self.items)

	def remove_item(self):
		print("This is your cart right now: ", self.items)
		removeItem = input("Please enter the name of the item to remove: ")

		for item in self.items:
			if removeItem.lower() == item.lower():
				self.items.remove(item)
				print("Item has been removed!!")
				print("\n_________________________")
				print("Here is your updated cart: ", self.items)
			else:
				print("Item not found....")

	def display_Cart(self):
		if len(self.items) == 0:
			print("Cart is empty!! Please add Items in the cart.")

		for item in self.items:
			print(item)
			print("__________________________")

c1 = Cart()

while True:
	print("\n________________________________")
	choice = int(input("Enter the number to perform, if you want to: \n1. Add Item in the Cart \n2. Remove Item in the Cart \n3. Display Cart Items\nLet us know: "))

	if choice == 1:
		c1.add_item()
	elif choice == 2:
		c1.remove_item()
	elif choice == 3:
		c1.display_Cart()
	else:
		print("Invalid choice Try again...\n")
