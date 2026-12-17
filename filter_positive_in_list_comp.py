n = int(input("Enter the size of the array: "))
list1 = [int(input("Enter the number: ")) for x in range(n)]
print(list1)

positive_list = [x for x in list1 if x > 0]

print(positive_list)