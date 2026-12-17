contact_details = {}

n = int(input("Enter the number of contacts you have: "))

for i in range(n):
	name = input("Enter name: ")
	mobile = int(input("Enter mobile number: "))
	contact_details[name] = mobile

for x,y in contact_details.items():
	print(f"Contact: {x},{y}")


search = input("Search for contact: ")

for key,value in contact_details.items():
	if key == search:
		print(f"Contact found: {value}")
		break


