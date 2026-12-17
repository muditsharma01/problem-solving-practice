nums =[5,6,7,9,4,8,2,1]
search = 8


def sorting(nums):

	for i in range(0,len(nums)):
		temp = 0
		for j in range(i+1,len(nums)):
			if nums[i] > nums[j]:
				temp = nums[j]
				nums[j] = nums[i]
				nums[i] = temp
	return nums

def bin_search(nums,search):

	left = 0
	right = len(nums)-1

	while left <= right:
		mid = (left+right)//2

		if nums[mid] == search:
			return mid 
		if nums[mid] < search:
			left = mid + 1
		if nums[mid] > search:
			right= mid-1

	return -1

print(sorting(nums))
print(bin_search(nums,search))
