list1 = [10,20,30,40,55,66,67,80,90]
target = 6

def linear_serach(list1,target):

	for x in range(len(list1)):
		if list1[x] == target:
			return f"Found at: {x}"

	return "Not Found!!"


print(linear_serach(list1,target))