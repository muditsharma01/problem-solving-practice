



def atm_withdraw(balance, amount):

	if amount % 100 != 0:
		print("Please put a multiple of 100 amount")
		return -1
	elif amount>balance:
		print("Insufficient Funds!!")
		return None
	else:
		updated_balance = balance - amount
		print("\n Transaction Successfull!!")
		
		return updated_balance 








balance = int(input("Enter your bank balance: "))
amount = int(input("Enter the amount you want to withdraw: "))

print(atm_withdraw(balance,amount))