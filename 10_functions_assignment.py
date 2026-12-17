

def is_eligible(age,has_voter_id,has_aadhar,has_criminal_record):

	if age<18:
		return False
	if has_voter_id == "N":
		return False
	if has_aadhar == "N":
		return False
	if has_criminal_record == "Y":
		return False

	return True






print("Please give the following details: ")
age = int(input("Age: "))
has_voter_id = input("(Y/N):")
has_aadhar = input("(Y/N):")
has_criminal_record = input("(Y/N):")

result = is_eligible(age,has_voter_id,has_aadhar,has_criminal_record)

if result:
	print("You are Eligible")
else:
	print("You are not Eligible")