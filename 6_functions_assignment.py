
def atm_withdraw(amount):
	if amount % 100 !=0:
		print("Invalid Amount...")
	elif amount>20000:
		print("Limit Exceeded...")

	else:
		two_thou_notes = amount//2000
		rem = amount%2000

		five_hund_notes = rem//500
		rem = rem % 500

		hund_notes = rem // 100

		if two_thou_notes > 0:
			print("2000 notes are: ", two_thou_notes)
		if five_hund_notes > 0:
			print("500 notes are: ", five_hund_notes)
		if hund_notes > 0:
			print("100 notes are: ", hund_notes)


amount = int(input("Enter the amount to withdraw: "))
atm_withdraw(amount)