
nums = [12,45,7,89,23]

def max_value(nums):
	max = 0
	for x in nums:
		if x>max:
			max = x 
	smax = 0
	for x in nums:
		if x > smax and x < max:
			smax = x  

	print("Max value is: ", max)
	print("Second max value is: ", smax) 



max_value(nums)
