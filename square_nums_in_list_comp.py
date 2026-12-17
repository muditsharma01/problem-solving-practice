n = int(input("enter the size of the list: "))
list1 = [int(input("Enter the number: ")) for x in range(n)]
print(list1)

square_list = [(sq**2) for sq in list1 ]
print(square_list)