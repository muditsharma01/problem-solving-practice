nums = [2,4,3,5,7,8,1]
target = 9

i = 0
length = len(nums)-1
for x in nums:
	j=i+1
	while j<=length:
		if x+nums[j] == target:
			print(x,nums[j])
			break
		else:
			j+=1

