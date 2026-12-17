n = int(input("Enter the size of the list: "))
list1 = [int(input("enter a number: ")) for x in range(n)]
print("Original list: ", list1)

even_list = [x for x in list1 if x%2 ==0]
print("even list: ", even_list)