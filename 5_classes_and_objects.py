class Inventory:

	def getDetails(self):
		self.id = int(input("Enter ID number of product: "))
		self.name = input("Enter the name of the product: ")
		self.price = float(input("Enter the price of the product: "))
		self.quantity = int(input("Enter the quantity: "))

	def update_quantity(self):
		choice = int(input("If you want to add the stock, press 1, or if you want to remove the quantity, press 2: "))

		if choice == 1:
			add_quantity = int(input("Please enter the number you want to update the quantity with: "))
			self.quantity+=add_quantity
			print("Updated quantity is: ", self.quantity)
			print("_____________________________________")
		elif choice == 2:
			decrease = int(input("Please enter the number you want to update the quantity with: "))
			self.quantity-=decrease
			print("Updated quantity is: ", self.quantity)
			print("_____________________________________")
		else:
			print("Wrong info input")

	def display_details(self):
		print("\n Here are the updated details: ")
		print("ID: ", self.id)
		print("Name of Product: ", self.name)
		print("Quantity: ", self.quantity)
		print("Price: ", self.price)
		print("Total Bill: ", self.quantity * self.price)
		print("========================================")


i1 = Inventory()
i1.getDetails()
i1.update_quantity()
i1.display_details()
