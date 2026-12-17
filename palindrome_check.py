num = int(input("Enter a number: "))
temp = num
rev = 0
while temp > 0:
	digit = temp %10
	rev = rev * 10 + digit
	temp = temp //10

if rev == num:
	print(f"{num} is a Palidrome number")
else:
	print(f"{num} is not a Palindrome number")


