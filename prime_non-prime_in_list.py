list1 = []
n = int(input("Enter the size of the list: "))
print(f"Enter {n} elements in list: ")
for items in range(0,n):
	list1.append(int(input()))

prime_list = []

non_prime_list = []

for x in list1:
	i = 1
	count = 0
	while i <= x//2:
		if x%i == 0:
			count+=1
		i+=1
	if count == 1:
		prime_list.append(x)
	else:
		non_prime_list.append(x)


print(list1)
print("Prime number list is: ")
print(prime_list)
print("Non Prime number list is: ")
print(non_prime_list)
