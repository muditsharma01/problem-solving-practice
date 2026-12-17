def is_valid_aadhar(aadhar):

	#checking first test case - length should be 12
	if len(aadhar) > 12 or len(aadhar) < 12:
		print("Please input 12 numbers of aadhar..")
		return False

	#checking second test case  - contains digit (0-9)

	if aadhar.isdigit() == False:
		print("please use digits of your aadhar only..")
		return False

	if aadhar[0] == "0":
		print("Aadhar must start from 1-9 not from 0..")
		return False

	return True


aadhar = input("Enter aadhar number: ")
print(is_valid_aadhar(aadhar))