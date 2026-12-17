n = int(input("enter a number: "))
i = 1
count = 0
while i <= n//2:
	if n%i == 0:
		count+=1
	i+=1
if count == 1:
	print(f"{n} is a prime number")
else:
	print(f"{n} is not a Prime number")