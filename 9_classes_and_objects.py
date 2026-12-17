'''

Simulate basic ATM functionalities using classes. 
1. Create a class Account with the following data members: 
o accountNumber (int) 
o accountHolder (string) 
o balance (float) 
2. Add member functions: 
o deposit() to add funds to the account. 
o withdraw() to withdraw funds (check for sufficient balance). 
o checkBalance() to display the current balance.

'''

class ATM:

	def __init__(self,accountNumber, accountHolder, balance):
		self.accountNumber = accountNumber
		self.accountHolder = accountHolder
		self.balance = balance


	def deposit(self):
		amount = int(input("Please enter the amount to deposit: "))
		self.balance += amount
		print("Your updated balance is: ", self.balance)
		print("___________________________________")
		

	def withdraw(self):
		amount = int(input("Please enter the amount to withdraw: "))
		if amount > self.balance:
			print("_____________________________\n")
			print("Insufficient funds for withdraw")
			print("_____________________________")
		else:
			self.balance -= amount
			print("Your updated balance is: ", self.balance)
			print("___________________________________")

	def displayBalance(self):
		print("Account Number: ",self.accountNumber)
		print("accountHolder: ", self.accountHolder)
		print("Remaining balance: ", self.balance)
		print("___________________________________")


b1 = ATM(123456789,"Mudit", 15000)


while True:
	choice = int(input("Please enter what you want to do\nPress 1, for Deposit\nPress2 for withdraw\nPress 3 for Dispalying Details\nLet us know: "))

	if choice == 1:
		b1.deposit()
	elif choice == 2:
		b1.withdraw()
	elif choice == 3:
		b1.displayBalance()
	else:
		print("Invalid choice, Please try again.")