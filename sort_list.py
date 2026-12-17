nums = [1,4,-3,8,10,2]

print("Original array is: ", nums)

i = 0


while i<len(nums)-1:
	j =i+1
	temp = 0 
	while j<= len(nums)-1:
		if nums[i] > nums[j]:
			temp = nums[i]
			nums[i] = nums[j]
			nums[j] = temp
		else:
			j+=1
	i+=1

print("Sorted array is: ", nums)