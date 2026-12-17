n = int(input("Enter the size of list: "))

list1 = [int(input("Etner the numbers: ")) for x in range(n)]
print("Current list: ", list1)
even_list = [x for x in list1 if x%2==0]
print("Even list: ", even_list)
