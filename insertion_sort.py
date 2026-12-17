nums =[1,4,2,3,5,7,6,8,10,9]



def insertion(nums):

	for i in range(1,len(nums)):

		temp = nums[i]
		j = i-1

		while j>=0 and nums[j] > temp:
			nums[j+1] = nums[j]
			j-=1
		nums[j+1] = temp
	return nums


print(insertion(nums))