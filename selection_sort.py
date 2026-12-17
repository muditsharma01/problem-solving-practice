nums =[5,6,7,9,4,8,2,1]


def selection_sort(nums):

	for i in range(0,len(nums)):
		min_index = i
		for j in range(i+1,len(nums)):
			if nums[j] < nums[min_index]:
				min_index = j

		nums[i], nums[min_index] = nums[min_index], nums[i]

	return nums

print(nums)
print("After sorting it is: ")
print(selection_sort(nums))
