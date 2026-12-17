nums = [1,2,3,4,5]

print("Original list is: ")
print(nums)

i = 0
j=  len(nums)-1

while i<= j:
	temp =0
	temp = nums[i]
	nums[i] = nums[j]
	nums[j] = temp
	i+=1
	j-=1

print("Reversed list is: ")
print(nums)