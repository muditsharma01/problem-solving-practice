n = int(input("Ente ra number: "))

count = 0
sum = 0
temp = n
while temp > 0:
	num = temp%10
	count+=1
	temp = temp//10

copy = n
while copy> 0:
	num = copy%10
	sum = sum + (num**count)
	copy = copy//10

if sum == n:
	print("It's an armstrong number")
else:
	print("It's not an armstrong number")