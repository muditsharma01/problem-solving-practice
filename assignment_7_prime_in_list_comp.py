nums = [2,3,1,4,6,8,10,11]

def is_prime(x):

	if x<2:
		return False

	for i in range(2,x):
		if x%i==0:
			return False
	return True

prime_list = [x for x in nums if is_prime(x)]
print(prime_list)