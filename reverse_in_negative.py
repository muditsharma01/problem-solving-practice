num = int(input("Enter a number: "))
temp = num
rev = 0
zero = num

print(f"Original number is: {num}")
if temp < 0:
    temp = -1 * temp

count = 0
while temp > 0:
    div = temp % 10
    rev = rev * 10 + div
    temp = temp // 10

while zero % 10 == 0:
    count+=1
    zero = zero // 10

if num < 0:
    print("-", end="")

while count > 0:
    print("0", end="")
    count -= 1

print(rev)

print("zero count: ", count)