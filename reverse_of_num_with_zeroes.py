num = int(input("Enter a number: "))
temp = num
rev = 0

while temp % 10 == 0:
    print(0, end="")
    temp = temp // 10

while temp > 0:
	div = temp % 10
	rev = rev * 10 + div
	temp = temp // 10


print(rev)

