nums = [1,2,3,2,4,5,1]

list1 = []

for n in nums:
	if n not in list1:
		list1.append(n)


print("Original list: ", nums)
print("Without Duplicates list: ", list1)

