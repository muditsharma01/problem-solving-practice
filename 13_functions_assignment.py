



def check_credit_card(num):

	digits = []

	for d in str(num):
		digits.append(int(d))


	new_list = digits[::-1]
	total = 0

	for i in range(len(new_list)):

		n = new_list[i]

		if i%2 == 1:
			n*=2

			if n>9:
				n=n-9

		total = total + n 

	if total % 10 == 0:
		print("Valid Credit Card number")
	else:
		print("Not valid credit card number")














num = int(input("Enter your credit card number: "))

check_credit_card(num)