blood_groups_set = {"O+", "A+", "B-", "AB+"}

#task allow user to check if specific blood group is available

print(f"Available Blood groups: {blood_groups_set}")
user_input = input("Enter required blood group: ")
if user_input in blood_groups_set:
	print(f"{user_input} is Available...")
else:
	print(f"{user_input} is NOT Available...")