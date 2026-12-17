nums = [1,4,-3,8,10,2]

print("Original array is: ", nums)




for i in range(0,len(nums)):
	j =i+1
	temp = 0 
	while j<= len(nums)-1:
		if nums[i] > nums[j]:
			temp = nums[i]
			nums[i] = nums[j]
			nums[j] = temp
		else:
			j+=1
	

print("Sorted array is: ", nums)