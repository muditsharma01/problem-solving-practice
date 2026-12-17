num = int(input("Enter a number: "))
temp = num
rev = 0

while temp > 0 or temp < 0:
	div = temp % 10
	rev = rev * 10 + div
	temp = temp // 10

print(f"Original number is: {num}")
print(f"Reverse number is: {rev}")

