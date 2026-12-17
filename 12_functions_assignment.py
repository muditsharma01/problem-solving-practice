#GCD - > store the factors in the list and then compare if it is in or not, if not then the last one is the GCD




def gcd_calc(a,b):

	if a < 1 or b<1:
		return 1

	a_factors = []
	b_factors = []

	for i in range(1,a+1):
		if a % i ==0:
			a_factors.append(i)

	for i in range(1,b+1):
		if b%i == 0:
			b_factors.append(i)

	gcd = 1

	for num in a_factors:
		if num in b_factors:
			gcd = num 


	return gcd


def lcm_calc(a,b,gcd):

	result = (a*b)//gcd 
	return result









a = int(input("Enter the first number: "))
b = int(input("Enter the second number: "))
gcd = gcd_calc(a,b)
lcm = lcm_calc(a,b,gcd)
print(f"GCD of {a} and {b} is: {gcd}")
print(f"LCM of {a} and {b} is: {lcm}")