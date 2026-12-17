nums =[5,6,7,9,4,8,2,1]
search = 7




def sorting_array(nums):
	for i in range(0,len(nums)):	
		temp = 0 
		for j in range(i+1, len(nums)):
			if nums[i] > nums[j]:
				temp = nums[i]
				nums[i] = nums[j]
				nums[j] = temp
	
	return nums

def binary_search(nums, search):
	l = 0
	r = len(nums)-1

	while l < r:
		mid = (l+r)//2

		if nums[mid] == search:
			return mid
		elif nums[mid] < search:
			l = mid+1
		else:
			r = mid-1

	return -1


sorting_array(nums)
print(nums)
x = binary_search(nums,search)
print("The element found at index: ", x)