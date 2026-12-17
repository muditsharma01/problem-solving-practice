a = 12534
b = 24
temp = a
num = b

while num>0:
	digit = num%10
	temp = a
	while temp>0:
		x = temp % 10
		if digit == x:
			print(f"{digit} is in first number")
			break
		temp = temp//10

	num = num//10