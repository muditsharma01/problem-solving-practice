class BankAccount:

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
		self.balance -= amount
		print("Your updated balance is: ", self.balance)
		print("___________________________________")

	def displayBalance(self):
		print("Account Number: ",self.accountNumber)
		print("accountHolder: ", self.accountHolder)
		print("Balance: ", self.balance)
		print("___________________________________")


b1 = BankAccount(123456789,"Mudit", 15000)
b1.deposit()
b1.withdraw()
b1.displayBalance()