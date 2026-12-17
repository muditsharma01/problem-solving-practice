line = input("Enter a sentence: ")

length_list = [x for x in line.split() if len(x) > 5]

print(length_list)