nums = [8, 3, 5, 4, 7, 6, 1, 2]


def merge_sort(nums):

	if len(nums)<=1:
		return nums

	mid = len(nums)//2

	left_half = nums[:mid]
	right_half = nums[mid:]
	left = merge_sort(left_half)
	right = merge_sort(right_half)
	return merge_array(left,right)

def merge_array(left,right):

	result = []
	i,j = 0,0
	n = len(left)
	m = len(right)

	while i<n and j<m:
		if left[i] <= right[j]:
			result.append(left[i])
			i+=1
		else:
			result.append(right[j])
			j+=1
	if i<n:
		while i<n:
			result.append(left[i])
			i+=1

	if j<m:
		while j<m:
			result.append(right[j])
			j+=1
	return result



print(merge_sort(nums))